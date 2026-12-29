"""PostgreSQL adatbázis kezelés SQLAlchemy-vel (TutorIA).

A kapcsolati URL a DATABASE_URL environment variable-ből jön
(railway PostgreSQL). Táblák:
  - parents:  szülői fiókok
  - children: gyerek profilok
  - password_reset_tokens: jelszó-visszaállító tokenek
  - chat_sessions, chat_messages: AI tanár beszélgetés
  - child_progress: tantárgyankénti haladás
  - vocabulary: idegen nyelvi szójegyzék
  - child_learning_time: tanulási idő követés
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import secrets
from datetime import date, datetime, timedelta, timezone
from typing import Any

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    JSON,
    String,
    Text,
    UniqueConstraint,
    create_engine,
    delete,
    func,
    select,
    update,
)
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship
from sqlalchemy.orm import sessionmaker
from sqlalchemy.sql import func

logger = logging.getLogger(__name__)

RESET_TOKEN_HOURS = 24


def _database_url() -> str:
    url = os.environ.get("DATABASE_URL")
    if not url:
        raise RuntimeError(
            "A DATABASE_URL environment variable nincs beállítva. "
            "Railway-en add hozzá a PostgreSQL service-hez."
        )
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+psycopg://", 1)
    elif url.startswith("postgresql://") and "+psycopg" not in url:
        url = url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


_engine = None
_SessionLocal = None


def _get_engine():
    global _engine
    if _engine is None:
        # KAPCSOLATOK SZÁMA. A SQLAlchemy alapból 5 kapcsolatot tart és 10-et
        # enged fölé — ez kevés, mióta a gunicorn 2 munkással és munkásonként
        # 12 szállal fut (lásd Procfile). Ha elfogynak a kapcsolatok, a szálak
        # sorban állnak, és a gyerek számára ez úgy néz ki, hogy lefagyott az
        # oldal. Munkásonként 12+8 = 20, két munkással 40 — a Railway
        # Postgresének ez bőven belefér.
        # pool_recycle: a Railway a sokáig tétlen kapcsolatot elvágja, és a
        # következő lekérdezés hibára futna; fél óránként magától újít.
        _url = _database_url()
        _opciok: dict = {"pool_pre_ping": True}
        # Csak a valódi adatbázis-kiszolgálónál van értelme: az SQLite egy
        # fájl, ott ezek a beállítások hibát okoznának.
        if not _url.startswith("sqlite"):
            # NÉGY MUNKÁS × 14 kapcsolat = 56. A Postgres alapból 100
            # kapcsolatot enged, tehát marad hely a karbantartó eszközöknek
            # és a Railway saját lekérdezéseinek is. Ha a munkások számát
            # emeled, EZT IS csökkentsd — különben a szálak nem a
            # processzorra, hanem egy szabad kapcsolatra várnának.
            _opciok.update(pool_size=10, max_overflow=4, pool_recycle=1800)
        _engine = create_engine(_url, **_opciok)
    return _engine


def _get_session_factory():
    global _SessionLocal
    if _SessionLocal is None:
        _SessionLocal = sessionmaker(
            bind=_get_engine(), autoflush=False, autocommit=False
        )
    return _SessionLocal


class Base(DeclarativeBase):
    pass


class Parent(Base):
    __tablename__ = "parents"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    # Mikor járt itt utoljára. Ebből derül ki, hogy egy család MÉG HASZNÁLJA-e
    # a szolgáltatást – a teszt legfontosabb kérdése. Utólag nem pótolható:
    # ami nem íródik ki menet közben, az örökre elveszett.
    last_seen: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    # Milyen gyakran kérjen jelentést a gyerekei haladásáról:
    # "heti" (alap) | "havi" | "napi" | "ki". CSAK a szülő állíthatja –
    # jelszóval a Fiókom oldalon, vagy a levélben lévő leiratkozó linkkel.
    ertesites: Mapped[str] = mapped_column(String(10), nullable=False,
                                           server_default="heti")
    utolso_ertesites: Mapped[date | None] = mapped_column(Date, nullable=True)
    # SZÜLŐI PIN – négy számjegy, titkosítva.
    # MIÉRT: a gyerek ugyanazon a gépen ugyanabban a munkamenetben ül, mint a
    # szülő. PIN nélkül át tudja írni a saját osztályát (és onnantól rossz
    # anyagot kap), belenézhet a testvére albumába, és ki tud jelentkeztetni.
    # Ez NEM jelszó: csak annyi a dolga, hogy egy gyerek ne menjen át rajta.
    szuloi_pin: Mapped[str | None] = mapped_column(String(255), nullable=True)
    # ELŐFIZETÉS. Üres = tesztidőszak: mindent elér, bő kerettel.
    # A csomag dönti el, MELYIK TANTERVET éri el, és mennyi tanulási perc
    # jár egy hónapra (lásd csomagok.py).
    csomag: Mapped[str | None] = mapped_column(String(32), nullable=True)
    csomag_lejar: Mapped[date | None] = mapped_column(Date, nullable=True)
    # MIKOR KEZDŐDÖTT az előfizetés. Ebből jön a FORDULÓNAP: a havi keret
    # nem a naptári hónap elsején indul újra, hanem akkor, amikor a szülő
    # fizet. Aki 15-én fizetett elő, annak 15-én induljon a következő
    # hónapja – különben az első hónapja fél hónap lenne.
    csomag_kezdet: Mapped[date | None] = mapped_column(Date, nullable=True)
    # MELYIK TANTERVRE szól az előfizetés: "HU" vagy "ES". A magyar és a
    # spanyol oldal KÜLÖN termék, külön kell megvenni – aki a magyarra
    # fizetett elő, a spanyol tantervet nem éri el. Üres = tesztidőszak,
    # olyankor mind a kettő nyitva.
    csomag_tanterv: Mapped[str | None] = mapped_column(String(2), nullable=True)
    # ÉRDEKLŐDÉS. A tesztidőszak egyetlen igazán fontos kérdésére válaszol:
    # HÁNYAN FIZETNÉNEK. Nem kérdőív – akkor íródik ki, amikor a szülő
    # elhasználta a havi keretét, LÁTTA a csomagokat, és rákattintott, hogy
    # szóljunk neki. Ez viselkedés, nem szándéknyilatkozat; a kérdőívre
    # bárki rábök, csak hogy tovább taníttathasson.
    erdeklodes: Mapped[str | None] = mapped_column(String(32), nullable=True)
    erdeklodes_datum: Mapped[date | None] = mapped_column(Date, nullable=True)
    # Milyen nyelven kattintott – ezen a nyelven kapja az indulás-levelet.
    erdeklodes_nyelv: Mapped[str | None] = mapped_column(String(2), nullable=True)
    # Mikor szóltunk utoljára, hogy elfogyott a tanulási kerete. Enélkül
    # minden órában újraküldenénk ugyanazt a levelet.
    keret_ertesitve: Mapped[date | None] = mapped_column(Date, nullable=True)
    # „RÉG JÁRTÁL ITT” EMLÉKEZTETŐ (2026-11-06): hányat küldtünk ebben a
    # tétlen időszakban (legfeljebb 2), és mikor az utolsót.
    emlekezteto_szam: Mapped[int | None] = mapped_column(Integer, nullable=True)
    emlekezteto_kuldve: Mapped[date | None] = mapped_column(Date, nullable=True)
    # Külön leiratkozás CSAK az emlékeztetőről – a heti jelentés marad.
    emlekezteto_ki: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    # MEGÚJÍTÁSI ÉRTESÍTŐ (Ley 10/2025): melyik fordulónapról szóltunk már.
    megujitas_ertesitve: Mapped[date | None] = mapped_column(Date, nullable=True)
    # E-MAIL-MEGERŐSÍTÉS (2026-11-10): True = regisztrált, de a levélben lévő
    # linket még nem nyomta meg. ÜRES (NULL) = régi fiók vagy megerősítve.
    megerositesre_var: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    # Mikor ment ki neki az indulás-levél. Amíg üres, még nem kapott.
    # Ez akadályozza meg, hogy bárki kétszer kapja meg ugyanazt.
    erdeklodes_ertesitve: Mapped[date | None] = mapped_column(Date, nullable=True)

    children: Mapped[list["Child"]] = relationship(
        back_populates="parent", cascade="all, delete-orphan"
    )
    reset_tokens: Mapped[list["PasswordResetToken"]] = relationship(
        back_populates="parent", cascade="all, delete-orphan"
    )


class Child(Base):
    __tablename__ = "children"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    parent_id: Mapped[int] = mapped_column(
        ForeignKey("parents.id", ondelete="CASCADE"), nullable=False
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    birth_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    age: Mapped[int | None] = mapped_column(Integer, nullable=True)
    grade: Mapped[str] = mapped_column(String(50), nullable=False)
    grade_hu: Mapped[int] = mapped_column(Integer, nullable=True)
    grade_es: Mapped[int] = mapped_column(Integer, nullable=True)
    country: Mapped[str] = mapped_column(String(2), nullable=False)
    curriculum: Mapped[str] = mapped_column(String(2), nullable=False, default="HU")
    region: Mapped[str | None] = mapped_column(String(10))
    # A tanár hangja tantervenként: "female" vagy "male".
    # A tanár NEVE ebből származik (lásd app.py TEACHER_PROFILES).
    voice_gender_hu: Mapped[str | None] = mapped_column(String(10), nullable=True)
    voice_gender_es: Mapped[str | None] = mapped_column(String(10), nullable=True)
    # A GYEREK neme: "fiu" vagy "lany". Csak arra kell, hogy melyik kabala
    # figura álljon mellette a chatben. Megadása nem kötelező – ha üres,
    # nem jelenik meg figura.
    gyerek_neme: Mapped[str | None] = mapped_column(String(10), nullable=True)
    # A kabala NEVE – a szülő írja át; üresen az alapnév (Bence/Lili, Hugo/Lucía, Robi, Pixi).
    kabala_nev: Mapped[str | None] = mapped_column(String(30), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    parent: Mapped["Parent"] = relationship(back_populates="children")


class PasswordResetToken(Base):
    __tablename__ = "password_reset_tokens"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    parent_id: Mapped[int] = mapped_column(
        ForeignKey("parents.id", ondelete="CASCADE"), nullable=False
    )
    token_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    used_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    parent: Mapped["Parent"] = relationship(back_populates="reset_tokens")


class ChatSession(Base):
    __tablename__ = "chat_sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    child_id: Mapped[int] = mapped_column(
        ForeignKey("children.id", ondelete="CASCADE"), nullable=False
    )
    subject: Mapped[str] = mapped_column(String(255), nullable=False)
    language: Mapped[str] = mapped_column(String(20), nullable=False, default="")
    topic_id: Mapped[str] = mapped_column(String(100), nullable=False, default="")
    grade: Mapped[int | None] = mapped_column(Integer, nullable=True, default=None)
    curriculum_position: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    messages: Mapped[list["ChatMessage"]] = relationship(
        back_populates="session", cascade="all, delete-orphan"
    )


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    session_id: Mapped[int] = mapped_column(
        ForeignKey("chat_sessions.id", ondelete="CASCADE"), nullable=False
    )
    role: Mapped[str] = mapped_column(String(20), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    # A beírós / kattintós gyakorló feladat JSON-ban. Enélkül az oldal
    # újratöltésekor eltűnt a feladatdoboz, és a gyerek nem tudott
    # válaszolni arra, amit épp kérdeztek tőle.
    feladat: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    session: Mapped["ChatSession"] = relationship(back_populates="messages")


class Vocabulary(Base):
    __tablename__ = "vocabulary"
    __table_args__ = (
        UniqueConstraint(
            "child_id",
            "subject",
            "language",
            "topic_id",
            "word_native",
            "word_foreign",
            name="uq_vocab_child_subject_words",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    child_id: Mapped[int] = mapped_column(
        ForeignKey("children.id", ondelete="CASCADE"), nullable=False
    )
    subject: Mapped[str] = mapped_column(String(255), nullable=False)
    language: Mapped[str] = mapped_column(String(20), nullable=False, default="")
    topic_id: Mapped[str | None] = mapped_column(String(100), nullable=True, default=None)
    word_native: Mapped[str] = mapped_column(String(255), nullable=False)
    word_foreign: Mapped[str] = mapped_column(String(255), nullable=False)
    learned_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


class ChildLearningTime(Base):
    """Tanulási idő követés – session-alapú."""
    __tablename__ = "child_learning_time"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    child_id: Mapped[int] = mapped_column(
        ForeignKey("children.id", ondelete="CASCADE"), nullable=False
    )
    subject: Mapped[str] = mapped_column(String(255), nullable=False)
    topic_id: Mapped[str | None] = mapped_column(String(100), nullable=True)
    # ÉVFOLYAM. A topic_id csak sorszám ("t1", "t2"…) az adott évfolyam
    # listájában, a témakörök NEVE pedig a hivatalos tantervben spirálisan
    # visszatér (pl. "Válogatás, halmazok" az 1. és a 3. osztályban is).
    # Évfolyam nélkül tehát az 1. osztály t1-e és a 3. osztály t1-e UGYANAZ
    # a kulcs volt, és a tanult percek átfolytak egyik osztályból a másikba.
    grade: Mapped[int | None] = mapped_column(Integer, nullable=True)
    date: Mapped[date] = mapped_column(Date, nullable=False)
    minutes: Mapped[float] = mapped_column(
        Float, nullable=False, default=0.0
    )
    session_start: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    session_end: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    # "voice" vagy "text": hangosan tanult-e a gyerek ebben az órában.
    # A chat oldal egészére vonatkozik, mert a gyerek ott választ módot –
    # ezért a SESSION szintjén tároljuk, nem fordulónként.
    mode: Mapped[str | None] = mapped_column(String(10), nullable=True)
    # MILYEN KÉSZÜLÉKRŐL TANUL: "telefon", "tablet", "asztali".
    # Enélkül nem lehetett megmondani, érdemes-e a telefonos felületbe
    # energiát tenni – csak tippelni lehetett. VISSZAMENŐLEG nem derül ki:
    # a régi sorokban üresen marad, ami így is helyes (nem tudjuk).
    keszulek: Mapped[str | None] = mapped_column(String(10), nullable=True)
    # SZERVEROLDALI IDŐMÉRÉS (2026-11-06). A böngésző mérése kijátszható
    # (le lehet tiltani a küldést), ezért a szerver is számol: a gyerek
    # tényleges lépései (chat üzenet, feladat-ellenőrzés) között eltelt időt
    # adja össze, lépésenként legfeljebb 3 percet. Az elszámolt perc soha nem
    # kevesebb ennél. Vitában ez a napló mutatja meg, mi történt.
    szerver_perc: Mapped[float | None] = mapped_column(Float, nullable=True)
    utolso_lepes: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True)
    # NAPI ÉRME (2026-12-23): ha ennél az óránál kapta meg a gyerek a nap első
    # valódi tanulásáért járó érmét, itt áll, mennyit. Így naponta és
    # tantárgyanként pontosan egyszer jár, és a puszta megnyitásért soha.
    napi_erme: Mapped[int | None] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


class VarosNapiErme(Base):
    """A város napi kis feladataiért kapott érme: feladatonként naponta egy sor."""
    __tablename__ = "varos_napi_erme"
    __table_args__ = (UniqueConstraint("child_id", "nap", "feladat"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    child_id: Mapped[int] = mapped_column(
        ForeignKey("children.id", ondelete="CASCADE"), nullable=False
    )
    nap: Mapped[date] = mapped_column(Date, nullable=False)
    feladat: Mapped[str] = mapped_column(String(20), nullable=False)
    erme: Mapped[int] = mapped_column(Integer, nullable=False)


class VarosNapiIdo(Base):
    """A szigeten töltött idő: gyerekenként naponta EGY szám (perc), semmi más.

    fix334 (2026-12-28, Sándor): a szülő külön lássa a tanulást és a szigetet.
    Csak a PIN mögötti szülői lapon látszik, 60 nap után törlődik."""
    __tablename__ = "varos_napi_ido"
    __table_args__ = (UniqueConstraint("child_id", "nap"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    child_id: Mapped[int] = mapped_column(
        ForeignKey("children.id", ondelete="CASCADE"), nullable=False
    )
    nap: Mapped[date] = mapped_column(Date, nullable=False)
    perc: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)


class ChildTopicScore(Base):
    """Témakörönkénti teszt eredmény (child + subject + grade + topic_id)."""

    __tablename__ = "child_topic_scores"
    __table_args__ = (
        UniqueConstraint(
            "child_id",
            "subject",
            "grade",
            "topic_id",
            name="uq_child_topic_score",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    child_id: Mapped[int] = mapped_column(
        ForeignKey("children.id", ondelete="CASCADE"), nullable=False
    )
    subject: Mapped[str] = mapped_column(String(255), nullable=False)
    grade: Mapped[int] = mapped_column(Integer, nullable=False)
    topic_id: Mapped[str] = mapped_column(String(32), nullable=False)
    topic_name: Mapped[str] = mapped_column(String(512), nullable=False)
    score: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    passed: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    topic_attempts: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    topic_learning_minutes: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    # Hányszor kapott már PONTOT ebből a témakörből. Ebből tudjuk, hogy a
    # mostani sikeres teszt az első teljesítés-e, vagy már ismétlés.
    pont_jutalom: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    # fix211 (Sándor): a legutóbbi teszt HIBÁI (kérdés → helyes válasz, soronként).
    # A tanár ebből tudja, mit kell a gyerekkel újra gyakorolnia.
    teszt_hibak: Mapped[str | None] = mapped_column(Text, nullable=True)


class ChildUsage(Base):
    """Napi fogyasztás gyerekenként – ebből derül ki a VALÓDI költség.

    Enélkül minden árazás tipp. Három dolgot mérünk, mert ez a három kerül
    pénzbe: a felolvasott karakterek (Azure/OpenAI hang), a felismert hang
    másodpercei, és az AI beszélgetés tokenjei.
    """

    __tablename__ = "child_usage"
    __table_args__ = (
        UniqueConstraint("child_id", "nap", name="uq_child_usage_nap"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    child_id: Mapped[int] = mapped_column(
        ForeignKey("children.id", ondelete="CASCADE"), nullable=False
    )
    nap: Mapped[date] = mapped_column(Date, nullable=False)
    tts_karakter: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    hang_mp: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    be_token: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    ki_token: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    keres: Mapped[int] = mapped_column(Integer, nullable=False, default=0)


class ChildProgress(Base):
    __tablename__ = "child_progress"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    child_id: Mapped[int] = mapped_column(
        ForeignKey("children.id", ondelete="CASCADE"), nullable=False
    )
    subject: Mapped[str] = mapped_column(String(255), nullable=False)
    topics_completed: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    last_position: Mapped[str | None] = mapped_column(String(255))
    level: Mapped[int] = mapped_column(Integer, default=0)
    early_placement_attempts: Mapped[int] = mapped_column(Integer, default=0)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    # Új gamifikációs mezők:
    xp: Mapped[int] = mapped_column(Integer, default=0)
    game_level: Mapped[int] = mapped_column(Integer, default=1)
    coins: Mapped[int] = mapped_column(Integer, default=0)
    streak_days: Mapped[int] = mapped_column(Integer, default=0)
    streak_last_date: Mapped[date | None] = mapped_column(Date, nullable=True)

    # Virtuális bolt – skinek:
    unlocked_skins: Mapped[str] = mapped_column(
        String(500), nullable=False, default="default"
    )
    active_skin: Mapped[str] = mapped_column(
        String(100), nullable=False, default="default"
    )


class ChildWallet(Base):
    """A gyerek pénztárcája – gyerekenként EGY sor.

    A child_progress tantárgyanként külön sor, ezért a tasakra költhető
    pont nem oda való: azt a gyerek egészére kell gyűjteni.

    pont          – elkölthető, ebből vesz tasakot
    osszes_pont   – amennyit valaha szerzett (csak statisztika, sosem csökken)
    erme          – duplikátumokból jön, később cserére lesz jó
    ingyen_tasak  – három azonos ritkaságú duplikátum egy ingyen tasakot ad
    """

    __tablename__ = "child_wallet"

    child_id: Mapped[int] = mapped_column(
        ForeignKey("children.id", ondelete="CASCADE"), primary_key=True
    )
    pont: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    osszes_pont: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    erme: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    ingyen_tasak: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    tasak_szam: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    # Kinézetek: melyik az aktív, és melyeket oldotta már fel ("alap,szivek").
    kinezet: Mapped[str] = mapped_column(String(32), nullable=False, default="alap")
    kinezetek: Mapped[str] = mapped_column(Text, nullable=False, default="alap")
    # Avatar: melyik a profilképe, és melyeket oldotta már fel. A saját,
    # kevert avatar kulcsa hosszabb ("sajat:2-copf-3-4"), ezért 64 karakter.
    avatar: Mapped[str] = mapped_column(String(64), nullable=False, default="gyerek1")
    avatarok: Mapped[str] = mapped_column(Text, nullable=False, default="")
    # Egyszeri átvezetés: a régi, tantárgyankénti coins összegét egyszer
    # hozzáadjuk az érméhez, hogy a gyereknek ne tűnjön el, amit összegyűjtött.
    regi_erme_atvezetve: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    # Egyetlen valuta lett: a pont beolvadt az érmébe. Ez a jelző mondja meg,
    # hogy a régi pontegyenleget már hozzáadtuk-e.
    pont_atvezetve: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class Tudasterkep(Base):
    """T1 (2026-12-03): mit tud a gyerek ennél a leckénél (chat session = témakör).

    Szó/fogalom → új / tanult / hibázott / biztos. A tanár promptjába minden
    körben ez kerül, nem a régi üzenetek. KÜLÖN TÁBLA, hogy ha a létrehozása
    elbukna, a chat_sessions lekérdezései ne álljanak le (mint 07-24-én).
    """

    __tablename__ = "tudasterkep"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    session_id: Mapped[int] = mapped_column(
        ForeignKey("chat_sessions.id", ondelete="CASCADE"), nullable=False, unique=True
    )
    adat: Mapped[str] = mapped_column(Text, nullable=False, default="{}")
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class ChildCard(Base):
    """Megszerzett tudáskártya (gyerek + kártya azonosító).

    A kártyák tartalma a kartyak.py-ban van, ide csak az azonosító kerül.
    A `darab` a duplikátumokat számolja: az első megszerzés 1, minden további
    ugyanabból a lapból növeli.
    """

    __tablename__ = "child_cards"
    __table_args__ = (
        UniqueConstraint("child_id", "card_id", name="uq_child_card"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    child_id: Mapped[int] = mapped_column(
        ForeignKey("children.id", ondelete="CASCADE"), nullable=False
    )
    card_id: Mapped[str] = mapped_column(String(120), nullable=False)
    darab: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    # Beragasztotta-e már az albumba. A megszerzés és a beragasztás két külön
    # dolog: a Panini-élmény fele az, hogy a gyerek maga teszi a helyére.
    beragasztva: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    szerezve: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


# ---------------------------------------------------------------------------
# Segédek
# ---------------------------------------------------------------------------


def _session() -> Session:
    return _get_session_factory()()


def _parent_dict(parent: Parent) -> dict[str, Any]:
    return {
        "id": parent.id,
        "email": parent.email,
        "password_hash": parent.password_hash,
        "created_at": parent.created_at,
        "megerositesre_var": bool(getattr(parent, "megerositesre_var", None)),
        "last_seen": parent.last_seen,
        "ertesites": parent.ertesites or "heti",
        "utolso_ertesites": parent.utolso_ertesites,
        "szuloi_pin": parent.szuloi_pin,
        "csomag": (getattr(parent, "csomag", None) or "").strip(),
        "csomag_lejar": getattr(parent, "csomag_lejar", None),
        "csomag_kezdet": getattr(parent, "csomag_kezdet", None),
        "csomag_tanterv": (getattr(parent, "csomag_tanterv", None) or "").strip().upper(),
        "erdeklodes": (getattr(parent, "erdeklodes", None) or "").strip(),
        "erdeklodes_datum": getattr(parent, "erdeklodes_datum", None),
        "van_pin": bool(parent.szuloi_pin),
        "emlekezteto_ki": bool(getattr(parent, "emlekezteto_ki", None)),
    }


def child_age_from_birth(birth_date: date) -> int:
    """Életkor születési dátumból (éves közelítés)."""
    return max(1, (date.today() - birth_date).days // 365)


def approximate_birth_from_age(age: int) -> date:
    """Régi profilok: közelítő születési dátum az age mezőből."""
    return date.today() - timedelta(days=int(age) * 365)


def compute_child_age(
    *,
    birth_date: date | None = None,
    age_legacy: int | None = None,
) -> int | None:
    """Megjelenített / logikai életkor – birth_date elsőbbsége."""
    if birth_date:
        return child_age_from_birth(birth_date)
    if age_legacy is not None:
        try:
            return int(age_legacy)
        except (TypeError, ValueError):
            pass
    return None


def _child_dict(child: Child) -> dict[str, Any]:
    bd = child.birth_date
    age_val = compute_child_age(birth_date=bd, age_legacy=child.age)
    grade_hu = child.grade_hu
    grade_es = child.grade_es
    if grade_hu is None:
        try:
            grade_hu = int(child.grade)
        except (ValueError, TypeError):
            grade_hu = 1
    if grade_es is None:
        try:
            grade_es = min(int(child.grade), 6)
        except (ValueError, TypeError):
            grade_es = 1
    return {
        "id": child.id,
        "parent_id": child.parent_id,
        "name": child.name,
        "birth_date": bd.isoformat() if bd else None,
        "age": age_val,
        "grade": child.grade,
        "grade_hu": grade_hu,
        "grade_es": grade_es,
        "country": child.country,
        "curriculum": getattr(child, "curriculum", child.country) or child.country,
        "region": child.region,
        "voice_gender_hu": getattr(child, "voice_gender_hu", None) or "female",
        "voice_gender_es": getattr(child, "voice_gender_es", None) or "female",
        "gyerek_neme": getattr(child, "gyerek_neme", None) or "",
        "kabala_nev": getattr(child, "kabala_nev", None) or "",
        "created_at": child.created_at,
        "needs_birth_date": bd is None,
    }


def _hash_token(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def init_db() -> None:
    """Létrehozza a táblákat, ha még nem léteznek."""
    Base.metadata.create_all(bind=_get_engine())
    ensure_children_birth_date_column()
    ensure_chat_sessions_language_column()
    ensure_chat_sessions_topic_id_column()
    ensure_child_learning_time_table()
    ensure_child_progress_extra_columns()
    ensure_topic_scores_extra_columns()
    ensure_children_curriculum_column()
    ensure_children_grade_columns()
    ensure_vocabulary_topic_id_column()
    ensure_chat_sessions_grade_column()
    ensure_children_voice_columns()
    ensure_child_cards_table()
    ensure_child_wallet_table()
    ensure_child_usage_table()
    ensure_parents_last_seen_column()
    ensure_learning_time_mode_column()
    ensure_learning_time_szerver_columns()
    ensure_learning_time_grade_column()
    ensure_parents_ertesites_columns()
    ensure_parents_pin_column()
    ensure_children_neme_column()
    ensure_children_kabala_nev_column()
    ensure_chat_messages_feladat_column()
    ensure_learning_time_keszulek_column()
    ensure_topic_scores_hibak_column()
    ensure_tudasterkep_table()
    ensure_wallet_avatar_columns()
    ensure_parents_csomag_columns()


def ensure_parents_csomag_columns() -> None:
    """parents.csomag / .csomag_lejar – az előfizetés."""
    from sqlalchemy import text

    for oszlop, tipus in (("csomag", "VARCHAR(32)"), ("csomag_lejar", "DATE"),
                          ("csomag_kezdet", "DATE"),
                          ("csomag_tanterv", "VARCHAR(2)"),
                          ("erdeklodes", "VARCHAR(32)"),
                          ("erdeklodes_datum", "DATE"),
                          # Milyen nyelven kattintott – ezen a nyelven kapja
                          # majd az indulás-levelet is.
                          ("erdeklodes_nyelv", "VARCHAR(2)"),
                          ("keret_ertesitve", "DATE"),
                          # Mikor ment ki neki az indulás-levél. Amíg üres,
                          # még nem kapott – így egy újratelepítés sem tudja
                          # kétszer kiküldeni ugyanannak.
                          ("erdeklodes_ertesitve", "DATE")):
        try:
            with _get_engine().begin() as conn:
                conn.execute(text(
                    f"ALTER TABLE parents ADD COLUMN IF NOT EXISTS {oszlop} {tipus}"))
            continue
        except Exception as exc:
            logger.warning("ensure_parents_csomag_columns(%s): kihagyva: %s", oszlop, exc)
        try:
            with _get_engine().begin() as conn:
                meglevo = {sor[1] for sor in conn.execute(text("PRAGMA table_info(parents)"))}
                if oszlop not in meglevo:
                    conn.execute(text(f"ALTER TABLE parents ADD COLUMN {oszlop} {tipus}"))
        except Exception as exc:
            logger.warning("ensure_parents_csomag_columns sqlite(%s): kihagyva: %s", oszlop, exc)


def set_parent_csomag(parent_id: int, csomag: str | None,
                      lejar: date | None = None,
                      tanterv: str | None = None) -> bool:
    """A szülő csomagjának beállítása.

    A `tanterv` ("HU" vagy "ES") mondja meg, MELYIK oldalra szól az
    előfizetés: a két tanterv külön termék.
    """
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if not p:
            return False
        uj = (csomag or "").strip() or None
        # Csomagváltáskor ÚJ ciklus indul: a fordulónap a váltás napja.
        if uj != p.csomag:
            p.csomag_kezdet = date.today() if uj else None
        p.csomag = uj
        p.csomag_lejar = lejar
        if tanterv is not None:
            p.csomag_tanterv = (tanterv or "").strip().upper()[:2] or None
        db.commit()
        return True
    finally:
        db.close()


def _json_sor(sor) -> dict:
    """Egy adatbázissor JSON-ba írható alakra. A dátum és a Decimal nem megy
    magától, a bájtsor sem."""
    tiszta = {}
    for kulcs, ertek in dict(sor).items():
        if hasattr(ertek, "isoformat"):
            tiszta[kulcs] = ertek.isoformat()
        elif isinstance(ertek, (bytes, bytearray)):
            tiszta[kulcs] = ertek.decode("utf-8", "replace")
        elif ertek is None or isinstance(ertek, (str, int, float, bool)):
            tiszta[kulcs] = ertek
        else:
            tiszta[kulcs] = str(ertek)
    return tiszta


def mentes_sorok():
    """AZ EGÉSZ ADATBÁZIS, sorról sorra kiadagolva.

    MIÉRT KELL: a Railway csomagjában nincs automatikus mentés. Ha az
    adatbázis elszáll, a gyerekek egész éves haladása vész el, és nincs mit
    visszaállítani. Ez a legolcsóbb biztosíték: egy letölthető fájl.

    MIÉRT NEM EGYBEN: az adatbázis már most 122 MB. Ha az egészet egyszerre
    húznánk a memóriába és egyetlen szöveggé fűznénk, a kérés vagy
    időtúllépésbe futna, vagy megenné a munkás teljes memóriáját. Így
    táblánként, soronként megy ki, és a letöltés azonnal elindul.

    Ad egy ("TABLA", név) jelzést minden tábla elején, utána ("SOR", adat)
    párokat. A hívó ebből rak össze JSON-t.
    """
    db = _session()
    try:
        for tabla in Base.metadata.sorted_tables:
            yield ("TABLA", tabla.name)
            eredmeny = db.execute(
                select(tabla).execution_options(yield_per=500)).mappings()
            for sor in eredmeny:
                yield ("SOR", _json_sor(sor))
    finally:
        db.close()


def szulok_keret_allapota() -> list[dict]:
    """Minden szülő: melyik csomag, mennyit tanultak, szóltunk-e már.

    Ebből dönti el az app, kinek fogyott el a kerete. A csomagok szabályai
    (mennyi jár, egyszeri-e) az app oldalán vannak — ide csak a NYERS
    adatot adjuk, hogy a két hely ne mondjon mást.
    """
    db = _session()
    try:
        ma = date.today()
        ho_eleje = ma.replace(day=1)
        perc_ossz: dict[int, float] = {}
        perc_ho: dict[int, float] = {}
        utolso_tanulas: dict[int, date] = {}
        gyerek_szulo = {c.id: c.parent_id for c in db.scalars(select(Child)).all()}
        tantervek: dict[int, set] = {}
        for c in db.scalars(select(Child)).all():
            tantervek.setdefault(c.parent_id, set()).add(
                (getattr(c, "curriculum", None) or c.country or "HU").upper())
        for t in db.scalars(select(ChildLearningTime)).all():
            pid = gyerek_szulo.get(t.child_id)
            if pid is None:
                continue
            perc = float(t.minutes or 0.0)
            perc_ossz[pid] = perc_ossz.get(pid, 0.0) + perc
            if t.date and t.date >= ho_eleje:
                perc_ho[pid] = perc_ho.get(pid, 0.0) + perc
            if t.date and perc > 0 and (pid not in utolso_tanulas or t.date > utolso_tanulas[pid]):
                utolso_tanulas[pid] = t.date

        ki = []
        for p in db.scalars(select(Parent)).all():
            tant = tantervek.get(p.id)
            ki.append({
                "id": p.id,
                "email": p.email,
                "csomag": (p.csomag or "").strip(),
                "csomag_lejar": p.csomag_lejar,
                "csomag_kezdet": p.csomag_kezdet,
                "keret_ertesitve": p.keret_ertesitve,
                "perc_ossz": round(perc_ossz.get(p.id, 0.0), 1),
                "perc_ho": round(perc_ho.get(p.id, 0.0), 1),
                "utolso_tanulas": utolso_tanulas.get(p.id),
                "regisztralt": p.created_at.date() if p.created_at else None,
                "ertesites": (p.ertesites or "heti"),
                "emlekezteto_szam": int(p.emlekezteto_szam or 0),
                "emlekezteto_kuldve": p.emlekezteto_kuldve,
                "emlekezteto_ki": bool(p.emlekezteto_ki),
                "megujitas_ertesitve": p.megujitas_ertesitve,
                "megerositesre_var": bool(p.megerositesre_var),
                # Ha a családnak CSAK spanyol tantervű gyereke van, spanyolul írunk.
                # fix164: gyerek nélkül a regisztráció nyelvén (eddig mindig magyar).
                "nyelv": (("es" if tant == {"ES"} else "hu") if tant
                          else (p.erdeklodes_nyelv or "hu")),
            })
        return ki
    except Exception:                                      # pragma: no cover
        logger.exception("szulok_keret_allapota(): nem sikerült")
        return []
    finally:
        db.close()


def emlekezteto_allit(parent_id: int, szam: int, kuldve: date | None) -> bool:
    """Az emlékeztető számlálója (0 = újra tanult, 1–2 = ennyit küldtünk)."""
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if not p:
            return False
        p.emlekezteto_szam = int(szam)
        p.emlekezteto_kuldve = kuldve
        db.commit()
        return True
    except Exception:                                      # pragma: no cover
        db.rollback()
        logger.exception("emlekezteto_allit(%s)", parent_id)
        return False
    finally:
        db.close()


def emlekezteto_ki_allit(parent_id: int, ki: bool) -> bool:
    """Emlékeztető ki/be – CSAK az emlékeztető, a heti jelentés nem."""
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if not p:
            return False
        p.emlekezteto_ki = bool(ki)
        db.commit()
        return True
    except Exception:                                      # pragma: no cover
        db.rollback()
        logger.exception("emlekezteto_ki_allit(%s)", parent_id)
        return False
    finally:
        db.close()


def megujitas_ertesitve_jelol(parent_id: int, fordulo: date) -> bool:
    """Erről a fordulónapról szóltunk (így egyszer megy ki fordulónként)."""
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if not p:
            return False
        p.megujitas_ertesitve = fordulo
        db.commit()
        return True
    except Exception:                                      # pragma: no cover
        db.rollback()
        logger.exception("megujitas_ertesitve_jelol(%s)", parent_id)
        return False
    finally:
        db.close()


def keret_ertesitve_jelol(parent_id: int) -> bool:
    """Szóltunk neki, hogy elfogyott a kerete — ma többet ne."""
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if not p:
            return False
        p.keret_ertesitve = date.today()
        db.commit()
        return True
    except Exception:                                      # pragma: no cover
        db.rollback()
        logger.exception("keret_ertesitve_jelol(%s)", parent_id)
        return False
    finally:
        db.close()


def ertesitendo_erdeklodok() -> list[dict]:
    """Kik VÁRJÁK az indulás-levelet, és még nem kapták meg.

    Csak az, aki tényleg azt mondta, hogy kérné — a „most nem" válasz nem
    kérés, annak nem küldünk semmit. Aki egyszer megkapta, az kiesik a
    listából, tehát egy újratelepítés sem tudja kétszer kiküldeni.
    """
    db = _session()
    try:
        sorok = db.scalars(
            select(Parent)
            .where(Parent.erdeklodes.is_not(None))
            .where(Parent.erdeklodes != "nem")
            .where(Parent.erdeklodes_ertesitve.is_(None))
            .order_by(Parent.erdeklodes_datum)).all()
        return [{"id": p.id, "email": p.email, "csomag": p.erdeklodes,
                 "nyelv": (p.erdeklodes_nyelv or "hu")} for p in sorok]
    except Exception:                                      # pragma: no cover
        logger.exception("ertesitendo_erdeklodok(): nem sikerült lekérni")
        return []
    finally:
        db.close()


def erdeklodes_ertesitve_jelol(parent_id: int) -> bool:
    """Kiment neki az indulás-levél – többet ne kapja meg."""
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if not p:
            return False
        p.erdeklodes_ertesitve = date.today()
        db.commit()
        return True
    except Exception:                                      # pragma: no cover
        db.rollback()
        logger.exception("erdeklodes_ertesitve_jelol(%s)", parent_id)
        return False
    finally:
        db.close()


def szulo_nyelv_beallit(parent_id: int, nyelv: str) -> None:
    """fix164: a regisztráció nyelve. Az erdeklodes_nyelv oszlopba kerül, CSAK
    ha még üres (az indulás-levél is ezt a nyelvet használja – ugyanaz a cél:
    milyen nyelven írjunk neki). Új oszlop nem kell."""
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if p and not p.erdeklodes_nyelv:
            p.erdeklodes_nyelv = "es" if (nyelv or "").lower().startswith("es") else "hu"
            db.commit()
    except Exception:
        db.rollback()
        logger.warning("szulo_nyelv_beallit sikertelen", exc_info=True)
    finally:
        db.close()


def szulo_nyelve(parent_id: int) -> str | None:
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        return (p.erdeklodes_nyelv or None) if p else None
    finally:
        db.close()


def set_erdeklodes(parent_id: int, csomag_kulcs: str, nyelv: str = "hu") -> bool:
    """„Szólj, amikor indul" – a szülő megjelölte, melyik csomag kellene.

    Az ELSŐ jelölést tartjuk meg dátummal együtt; ha később másikra vált,
    a csomagot frissítjük, a dátumot nem. Így a mérés nem torzul: az
    számít, mikor döntötte el, hogy fizetne.
    """
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if not p:
            return False
        p.erdeklodes = (csomag_kulcs or "").strip()[:32] or None
        if p.erdeklodes and not p.erdeklodes_datum:
            p.erdeklodes_datum = date.today()
        p.erdeklodes_nyelv = (nyelv or "hu").strip().lower()[:2] or "hu"
        db.commit()
        return True
    finally:
        db.close()


def erdeklodok(napok: int = 365) -> list[dict]:
    """Kik jelezték, hogy fizetnének, és melyik csomagra. Az üzemeltetői
    áttekintéshez: ebből a számból lehet eldönteni, mikor indulhat éles."""
    db = _session()
    try:
        hatar = date.today() - timedelta(days=max(1, napok))
        sorok = db.scalars(
            select(Parent)
            .where(Parent.erdeklodes.is_not(None))
            .where(Parent.erdeklodes_datum >= hatar)
            .order_by(Parent.erdeklodes_datum.desc())).all()
        # HONNAN VAN A CSALÁD. A gyerek profiljában ott az ország, spanyol
        # oldalon az autonóm közösség is. Enélkül csak azt látnánk, hogy
        # valaki fizetne — azt nem, hogy hol érdemes hirdetni.
        honnan: dict[int, list] = {}
        if sorok:
            gyerekek = db.scalars(
                select(Child).where(
                    Child.parent_id.in_([p.id for p in sorok]))).all()
            for gy in gyerekek:
                par = honnan.setdefault(gy.parent_id, [])
                jel = (gy.country or "", gy.region or "")
                if jel not in par:
                    par.append(jel)
        return [{"email": p.email, "csomag": p.erdeklodes,
                 "datum": p.erdeklodes_datum,
                 "honnan": honnan.get(p.id, [])} for p in sorok]
    except Exception:                                      # pragma: no cover
        logger.exception("erdeklodok(): nem sikerült lekérni")
        return []
    finally:
        db.close()


def osszes_tanulasi_perc(parent_id: int) -> float:
    """A szülő ÖSSZES gyerekének minden eddigi tanulási perce.

    Az ingyenes próbához kell: az a keret EGYSZER jár, nem havonta. Ha
    havonta újraindulna, a család örökre tanulhatna havi egy keveset –
    a próbának nem ez a dolga.
    """
    db = _session()
    try:
        gyerekek = db.scalars(
            select(Child.id).where(Child.parent_id == parent_id)).all()
        if not gyerekek:
            return 0.0
        ossz = db.scalar(
            select(func.coalesce(func.sum(ChildLearningTime.minutes), 0))
            .where(ChildLearningTime.child_id.in_(gyerekek)))
        return float(ossz or 0.0)
    except Exception:                                      # pragma: no cover
        logger.exception("osszes_tanulasi_perc(): nem sikerült lekérni")
        return 0.0
    finally:
        db.close()


def tanulasi_perc_kozott(parent_id: int, tol: date, ig: date) -> float:
    """A szülő gyerekeinek tanulási perce két dátum között (mindkettő
    beleértve). Az előfizetés FORDULÓNAPJÁHOZ igazított kerethez kell."""
    db = _session()
    try:
        gyerekek = db.scalars(
            select(Child.id).where(Child.parent_id == parent_id)).all()
        if not gyerekek:
            return 0.0
        ossz = db.scalar(
            select(func.coalesce(func.sum(ChildLearningTime.minutes), 0))
            .where(ChildLearningTime.child_id.in_(gyerekek))
            .where(ChildLearningTime.date >= tol)
            .where(ChildLearningTime.date <= ig))
        return float(ossz or 0.0)
    except Exception:                                      # pragma: no cover
        logger.exception("tanulasi_perc_kozott(): nem sikerült lekérni")
        return 0.0
    finally:
        db.close()


def tanulasi_perc_naponta(parent_id: int, tol: date, ig: date) -> dict[date, float]:
    """A szülő gyerekeinek tanulási perce NAPONKÉNT, két dátum között
    (mindkettő beleértve) – EGY lekérdezéssel. A bérlet átvitt óráihoz kell:
    abból számoljuk ki fordulónként, mennyi fogyott (_bérlet_keret)."""
    db = _session()
    try:
        gyerekek = db.scalars(
            select(Child.id).where(Child.parent_id == parent_id)).all()
        if not gyerekek:
            return {}
        sorok = db.execute(
            select(ChildLearningTime.date,
                   func.coalesce(func.sum(ChildLearningTime.minutes), 0))
            .where(ChildLearningTime.child_id.in_(gyerekek))
            .where(ChildLearningTime.date >= tol)
            .where(ChildLearningTime.date <= ig)
            .group_by(ChildLearningTime.date)).all()
        return {d: float(m or 0.0) for d, m in sorok}
    except Exception:                                      # pragma: no cover
        logger.exception("tanulasi_perc_naponta(): nem sikerült lekérni")
        return {}
    finally:
        db.close()


SZERVER_LEPES_MAX_PERC = 3.0


def szerver_lepes(child_id: int) -> None:
    """A gyerek egy TÉNYLEGES lépése (üzenet, feladat-ellenőrzés) a szerveren.

    A legutóbb indított mai órájához hozzáadja az előző lépés óta eltelt
    időt, de legfeljebb 3 percet (a hosszabb szünet nem számít, ugyanúgy,
    mint a böngészőben). Az elszámolt perc ennél soha nem lehet kevesebb."""
    db = _session()
    try:
        row = db.scalars(
            select(ChildLearningTime)
            .where(ChildLearningTime.child_id == child_id)
            .where(ChildLearningTime.date == datetime.now(timezone.utc).date())
            .order_by(ChildLearningTime.session_start.desc())
            .limit(1)).first()
        if not row:
            return
        now = datetime.now(timezone.utc)
        elozo = row.utolso_lepes or row.session_start
        if elozo is not None and elozo.tzinfo is None:
            elozo = elozo.replace(tzinfo=timezone.utc)
        if elozo is not None:
            res = (now - elozo).total_seconds() / 60.0
            if 0 < res <= SZERVER_LEPES_MAX_PERC:
                row.szerver_perc = round(float(row.szerver_perc or 0.0) + res, 2)
        row.utolso_lepes = now
        if float(row.szerver_perc or 0.0) > float(row.minutes or 0.0):
            row.minutes = round(float(row.szerver_perc), 1)
        db.commit()
    except Exception:                                      # pragma: no cover
        db.rollback()
        logger.exception("szerver_lepes(): nem sikerült")
    finally:
        db.close()


def hangos_ora_jelol(child_id: int) -> None:
    """A gyerek MOSTANI (legutóbb indított mai) óráját hangosnak jelöli.

    A felolvasás (/api/voice/speak, hangos módban) hívja. Így az az óra
    számít hangosnak, amelyben a tanító ténylegesen felolvasott – a böngésző
    nem tudja „szövegesnek” hazudni. Csak akkor ír, ha még nem volt az."""
    db = _session()
    try:
        row = db.scalars(
            select(ChildLearningTime)
            .where(ChildLearningTime.child_id == child_id)
            .where(ChildLearningTime.date == datetime.now(timezone.utc).date())
            .order_by(ChildLearningTime.session_start.desc())
            .limit(1)).first()
        if row and row.mode != "voice":
            row.mode = "voice"
            db.commit()
    except Exception:                                      # pragma: no cover
        db.rollback()
        logger.exception("hangos_ora_jelol(): nem sikerült")
    finally:
        db.close()


def hangos_perc_kozott(parent_id: int, tol: date | None, ig: date) -> float:
    """A szülő gyerekeinek HANGOS órákban töltött perce (tol=None: kezdettől)."""
    db = _session()
    try:
        gyerekek = db.scalars(
            select(Child.id).where(Child.parent_id == parent_id)).all()
        if not gyerekek:
            return 0.0
        q = (select(func.coalesce(func.sum(ChildLearningTime.minutes), 0))
             .where(ChildLearningTime.child_id.in_(gyerekek))
             .where(ChildLearningTime.mode == "voice")
             .where(ChildLearningTime.date <= ig))
        if tol is not None:
            q = q.where(ChildLearningTime.date >= tol)
        return float(db.scalar(q) or 0.0)
    except Exception:                                      # pragma: no cover
        logger.exception("hangos_perc_kozott(): nem sikerült lekérni")
        return 0.0
    finally:
        db.close()


def havi_tanulasi_perc(parent_id: int, ev: int, honap: int) -> float:
    """A szülő ÖSSZES gyerekének tanulási perce egy adott hónapban.

    A keretet a szülő fizeti, ezért a gyerekek együtt fogyasztják.
    """
    from calendar import monthrange
    db = _session()
    try:
        elso = date(ev, honap, 1)
        utolso = date(ev, honap, monthrange(ev, honap)[1])
        gyerek_idk = [c.id for c in db.scalars(
            select(Child).where(Child.parent_id == parent_id)).all()]
        if not gyerek_idk:
            return 0.0
        sorok = db.scalars(
            select(ChildLearningTime).where(
                ChildLearningTime.child_id.in_(gyerek_idk),
                ChildLearningTime.date >= elso,
                ChildLearningTime.date <= utolso,
            )
        ).all()
        return round(sum(r.minutes or 0 for r in sorok), 1)
    finally:
        db.close()


def ensure_wallet_avatar_columns() -> None:
    """child_wallet.avatar / .avatarok – a gyerek profilképe."""
    from sqlalchemy import text

    for oszlop, tipus in (("avatar", "VARCHAR(64)"), ("avatarok", "TEXT")):
        try:
            with _get_engine().begin() as conn:
                conn.execute(text(
                    f"ALTER TABLE child_wallet ADD COLUMN IF NOT EXISTS {oszlop} {tipus}"))
            continue
        except Exception as exc:
            logger.warning("ensure_wallet_avatar_columns(%s): kihagyva: %s", oszlop, exc)
        # SQLite: nincs „IF NOT EXISTS", ezért előbb megnézzük.
        try:
            with _get_engine().begin() as conn:
                meglevo = {sor[1] for sor in conn.execute(text("PRAGMA table_info(child_wallet)"))}
                if oszlop not in meglevo:
                    conn.execute(text(f"ALTER TABLE child_wallet ADD COLUMN {oszlop} {tipus}"))
        except Exception as exc:
            logger.warning("ensure_wallet_avatar_columns sqlite(%s): kihagyva: %s", oszlop, exc)


def ensure_chat_messages_feladat_column() -> None:
    """chat_messages.feladat – a beírós/kattintós feladat JSON-ja."""
    from sqlalchemy import text

    try:
        with _get_engine().begin() as conn:
            conn.execute(text(
                "ALTER TABLE chat_messages ADD COLUMN IF NOT EXISTS feladat TEXT"))
        return
    except Exception as exc:
        logger.warning("ensure_chat_messages_feladat_column: kihagyva: %s", exc)

    # SQLite nem ismeri az „IF NOT EXISTS" alakot – ott megnézzük előbb.
    try:
        with _get_engine().begin() as conn:
            oszlopok = {sor[1] for sor in conn.execute(text("PRAGMA table_info(chat_messages)"))}
            if "feladat" not in oszlopok:
                conn.execute(text("ALTER TABLE chat_messages ADD COLUMN feladat TEXT"))
    except Exception as exc:
        logger.warning("ensure_chat_messages_feladat_column (sqlite): kihagyva: %s", exc)


def ensure_tudasterkep_table() -> None:
    """T1: a tudástérkép táblája. Hiba esetén csak naplóz – a chat megy tovább."""
    try:
        Tudasterkep.__table__.create(bind=_get_engine(), checkfirst=True)
    except Exception as exc:
        logger.warning("ensure_tudasterkep_table: kihagyva: %s", exc)


def tudasterkep_olvas(session_id: int) -> dict:
    """A lecke tudástérképe; hiba vagy hiány esetén üres szótár."""
    db = _session()
    try:
        row = db.scalar(select(Tudasterkep).where(Tudasterkep.session_id == session_id))
        if not row or not row.adat:
            return {}
        adat = json.loads(row.adat)
        return adat if isinstance(adat, dict) else {}
    except Exception as exc:
        logger.warning("tudasterkep_olvas: %s", exc)
        return {}
    finally:
        db.close()


def tudasterkep_ment(session_id: int, adat: dict) -> None:
    db = _session()
    try:
        szoveg = json.dumps(adat or {}, ensure_ascii=False)
        row = db.scalar(select(Tudasterkep).where(Tudasterkep.session_id == session_id))
        if row:
            row.adat = szoveg
        else:
            db.add(Tudasterkep(session_id=session_id, adat=szoveg))
        db.commit()
    except Exception as exc:
        db.rollback()
        logger.warning("tudasterkep_ment: %s", exc)
    finally:
        db.close()


def naplo_szoveg(db_n: int = 3) -> str:
    """H7 (12-04): az utolsó db_n óra teljes szövege + feladatai + tudástérképe,
    sima szövegként. Csak a próbaoldal /admin/naplo oldala hívja."""
    db = _session()
    try:
        utolso = (
            select(ChatMessage.session_id, func.max(ChatMessage.id).label("m"))
            .group_by(ChatMessage.session_id)
            .order_by(func.max(ChatMessage.id).desc())
            .limit(db_n)
        )
        sorok: list[str] = []
        for sid, _m in db.execute(utolso).all():
            sess = db.get(ChatSession, sid)
            if not sess:
                continue
            sorok.append("=" * 70)
            sorok.append(f"ÓRA #{sid} · gyerek {sess.child_id} · {sess.subject} · nyelv: {sess.language or '-'} "
                         f"· témakör: {sess.topic_id} · évfolyam: {sess.grade}")
            sorok.append("=" * 70)
            uz = db.scalars(select(ChatMessage).where(ChatMessage.session_id == sid)
                            .order_by(ChatMessage.id)).all()
            for m in uz:
                ido = m.created_at.strftime("%m-%d %H:%M") if m.created_at else ""
                sorok.append(f"\n[{ido}] {'GYEREK' if m.role == 'user' else 'TANÁR'}: {m.content}")
                if m.feladat:
                    sorok.append(f"   FELADAT: {m.feladat}")
            tk = db.scalar(select(Tudasterkep).where(Tudasterkep.session_id == sid))
            sorok.append("\nTUDÁSTÉRKÉP: " + (tk.adat if tk else "(nincs)"))
            sorok.append("")
        return "\n".join(sorok) or "Még nincs óra."
    except Exception as exc:
        logger.warning("naplo_szoveg: %s", exc)
        return f"Hiba: {exc}"
    finally:
        db.close()


def ensure_topic_scores_hibak_column() -> None:
    """child_topic_scores.teszt_hibak – a legutóbbi teszt hibái (fix211)."""
    from sqlalchemy import text

    try:
        with _get_engine().begin() as conn:
            conn.execute(text(
                "ALTER TABLE child_topic_scores ADD COLUMN IF NOT EXISTS teszt_hibak TEXT"))
        return
    except Exception as exc:
        logger.warning("ensure_topic_scores_hibak_column: kihagyva: %s", exc)

    # SQLite nem ismeri az „IF NOT EXISTS" alakot – ott megnézzük előbb.
    try:
        with _get_engine().begin() as conn:
            oszlopok = {sor[1] for sor in conn.execute(text("PRAGMA table_info(child_topic_scores)"))}
            if "teszt_hibak" not in oszlopok:
                conn.execute(text("ALTER TABLE child_topic_scores ADD COLUMN teszt_hibak TEXT"))
    except Exception as exc:
        logger.warning("ensure_topic_scores_hibak_column (sqlite): kihagyva: %s", exc)


def ensure_learning_time_keszulek_column() -> None:
    """child_learning_time.keszulek – telefon / tablet / asztali."""
    from sqlalchemy import text

    try:
        with _get_engine().begin() as conn:
            conn.execute(text(
                "ALTER TABLE child_learning_time ADD COLUMN IF NOT EXISTS "
                "keszulek VARCHAR(10)"))
        return
    except Exception as exc:
        logger.warning("ensure_learning_time_keszulek_column: kihagyva: %s", exc)

    # SQLite nem ismeri az „IF NOT EXISTS" alakot – ott megnézzük előbb.
    try:
        with _get_engine().begin() as conn:
            oszlopok = {sor[1] for sor in conn.execute(
                text("PRAGMA table_info(child_learning_time)"))}
            if "keszulek" not in oszlopok:
                conn.execute(text(
                    "ALTER TABLE child_learning_time ADD COLUMN keszulek VARCHAR(10)"))
    except Exception as exc:
        logger.warning("ensure_learning_time_keszulek_column (sqlite): "
                       "kihagyva: %s", exc)


def ensure_children_neme_column() -> None:
    """children.gyerek_neme – a kabala figura választása.

    Lehetséges értékek: „fiu", „lany", „robot" (a mozgó figura), vagy
    NULL/üres, ha a szülő nem ad meg semmit — akkor nincs kabala.
    """
    from sqlalchemy import text

    try:
        with _get_engine().begin() as conn:
            conn.execute(text(
                "ALTER TABLE children ADD COLUMN IF NOT EXISTS "
                "gyerek_neme VARCHAR(10)"))
        return
    except Exception as exc:
        logger.warning("ensure_children_neme_column: kihagyva: %s", exc)

    # Az SQLite nem ismeri az „ADD COLUMN IF NOT EXISTS” alakot. Ott
    # megnézzük, van-e már ilyen oszlop, és ha nincs, egyszerűen hozzáadjuk.
    # Enélkül helyi (SQLite) futtatásnál a gyereklekérdezés hibára futna.
    try:
        with _get_engine().begin() as conn:
            oszlopok = {sor[1] for sor in conn.execute(text("PRAGMA table_info(children)"))}
            if "gyerek_neme" not in oszlopok:
                conn.execute(text("ALTER TABLE children ADD COLUMN gyerek_neme VARCHAR(10)"))
    except Exception as exc:
        logger.warning("ensure_children_neme_column (sqlite): kihagyva: %s", exc)


def ensure_children_kabala_nev_column() -> None:
    """children.kabala_nev – a kabala neve (a szülő adhatja meg)."""
    from sqlalchemy import text

    try:
        with _get_engine().begin() as conn:
            conn.execute(text(
                "ALTER TABLE children ADD COLUMN IF NOT EXISTS kabala_nev VARCHAR(30)"))
        return
    except Exception as exc:
        logger.warning("ensure_children_kabala_nev_column: kihagyva: %s", exc)
    try:
        with _get_engine().begin() as conn:
            oszlopok = {sor[1] for sor in conn.execute(text("PRAGMA table_info(children)"))}
            if "kabala_nev" not in oszlopok:
                conn.execute(text("ALTER TABLE children ADD COLUMN kabala_nev VARCHAR(30)"))
    except Exception as exc:
        logger.warning("ensure_children_kabala_nev_column (sqlite): kihagyva: %s", exc)


def ensure_parents_last_seen_column() -> None:
    """parents.last_seen – mikor volt a szülő utoljára aktív."""
    from sqlalchemy import text

    try:
        with _get_engine().begin() as conn:
            conn.execute(text(
                "ALTER TABLE parents ADD COLUMN IF NOT EXISTS "
                "last_seen TIMESTAMPTZ"))
    except Exception as exc:
        logger.warning("ensure_parents_last_seen_column: kihagyva: %s", exc)


def ensure_parents_pin_column() -> None:
    """parents.szuloi_pin – a szülői rész négyjegyű kódja, titkosítva."""
    from sqlalchemy import text

    try:
        with _get_engine().begin() as conn:
            conn.execute(text(
                "ALTER TABLE parents ADD COLUMN IF NOT EXISTS "
                "szuloi_pin VARCHAR(255)"))
    except Exception as exc:
        logger.warning("ensure_parents_pin_column: kihagyva: %s", exc)


def ensure_parents_ertesites_columns() -> None:
    """A szülői jelentés beállítása és a legutóbbi küldés napja."""
    from sqlalchemy import text

    for stmt in (
        "ALTER TABLE parents ADD COLUMN IF NOT EXISTS "
        "ertesites VARCHAR(10) NOT NULL DEFAULT 'heti'",
        "ALTER TABLE parents ADD COLUMN IF NOT EXISTS utolso_ertesites DATE",
        "ALTER TABLE parents ADD COLUMN IF NOT EXISTS emlekezteto_szam INTEGER",
        "ALTER TABLE parents ADD COLUMN IF NOT EXISTS emlekezteto_kuldve DATE",
        "ALTER TABLE parents ADD COLUMN IF NOT EXISTS emlekezteto_ki BOOLEAN",
        "ALTER TABLE parents ADD COLUMN IF NOT EXISTS megujitas_ertesitve DATE",
        "ALTER TABLE parents ADD COLUMN IF NOT EXISTS megerositesre_var BOOLEAN",
    ):
        try:
            with _get_engine().begin() as conn:
                conn.execute(text(stmt))
        except Exception as exc:
            logger.warning("ensure_parents_ertesites_columns: kihagyva: %s", exc)


def ensure_learning_time_mode_column() -> None:
    """child_learning_time.mode – hangos vagy szöveges órán tanult-e."""
    from sqlalchemy import text

    try:
        with _get_engine().begin() as conn:
            conn.execute(text(
                "ALTER TABLE child_learning_time ADD COLUMN IF NOT EXISTS "
                "mode VARCHAR(10)"))
    except Exception as exc:
        logger.warning("ensure_learning_time_mode_column: kihagyva: %s", exc)


def ensure_learning_time_szerver_columns() -> None:
    """child_learning_time.szerver_perc + utolso_lepes – szerveroldali mérés."""
    from sqlalchemy import text

    for sql in ("ALTER TABLE child_learning_time ADD COLUMN IF NOT EXISTS "
                "szerver_perc FLOAT",
                "ALTER TABLE child_learning_time ADD COLUMN IF NOT EXISTS "
                "utolso_lepes TIMESTAMP WITH TIME ZONE",
                "ALTER TABLE child_learning_time ADD COLUMN IF NOT EXISTS "
                "napi_erme INTEGER"):
        try:
            with _get_engine().begin() as conn:
                conn.execute(text(sql))
        except Exception as exc:
            logger.warning("ensure_learning_time_szerver_columns: kihagyva: %s", exc)


def ensure_learning_time_grade_column() -> None:
    """child_learning_time.grade – melyik ÉVFOLYAMON gyűlt a tanult idő.

    Enélkül a tanult percek átfolytak az évfolyamok között: a topic_id csak
    sorszám az adott évfolyam listájában, a témakörnevek pedig a hivatalos
    tantervben spirálisan visszatérnek. A régi soroknak a gyerek mostani
    évfolyamát adjuk – ez a lehető legjobb visszamenőleges becslés, és csak
    egyszer fut le, mert utána már nincs üres érték.
    """
    from sqlalchemy import text

    try:
        with _get_engine().begin() as conn:
            conn.execute(text(
                "ALTER TABLE child_learning_time ADD COLUMN IF NOT EXISTS "
                "grade INTEGER"))
            conn.execute(text(
                "UPDATE child_learning_time AS clt SET grade = "
                "COALESCE(c.grade_hu, c.grade_es) "
                "FROM children AS c "
                "WHERE clt.child_id = c.id AND clt.grade IS NULL"))
    except Exception as exc:
        logger.warning("ensure_learning_time_grade_column: kihagyva: %s", exc)


def ensure_children_voice_columns() -> None:
    """voice_gender_hu / voice_gender_es oszlopok (tanár hangja tantervenként)."""
    from sqlalchemy import text

    engine = _get_engine()
    stmts = (
        "ALTER TABLE children ADD COLUMN IF NOT EXISTS "
        "voice_gender_hu VARCHAR(10)",
        "ALTER TABLE children ADD COLUMN IF NOT EXISTS "
        "voice_gender_es VARCHAR(10)",
        "UPDATE children SET voice_gender_hu = 'female' WHERE voice_gender_hu IS NULL",
        "UPDATE children SET voice_gender_es = 'female' WHERE voice_gender_es IS NULL",
    )
    for stmt in stmts:
        try:
            with engine.begin() as conn:
                conn.execute(text(stmt))
        except Exception as exc:
            logger.warning(
                "ensure_children_voice_columns: kihagyva (%s): %s", stmt, exc
            )


def ensure_children_grade_columns() -> None:
    """grade_hu / grade_es oszlopok hozzáadása + backfill a régi grade-ből."""
    from sqlalchemy import text

    engine = _get_engine()
    stmts = (
        "ALTER TABLE children ADD COLUMN IF NOT EXISTS grade_hu INTEGER",
        "ALTER TABLE children ADD COLUMN IF NOT EXISTS grade_es INTEGER",
        "UPDATE children SET grade_hu = CAST(grade AS INTEGER) WHERE grade_hu IS NULL",
        "UPDATE children SET grade_es = LEAST(CAST(grade AS INTEGER), 6) WHERE grade_es IS NULL",
    )
    for stmt in stmts:
        try:
            with engine.begin() as conn:
                conn.execute(text(stmt))
        except Exception as exc:
            logger.warning(
                "ensure_children_grade_columns: kihagyva (%s): %s",
                exc.__class__.__name__,
                stmt,
            )


def ensure_children_curriculum_column() -> None:
    """curriculum oszlop hozzáadása a children táblához (HU | ES)."""
    from sqlalchemy import text

    engine = _get_engine()
    stmts = (
        "ALTER TABLE children ADD COLUMN IF NOT EXISTS "
        "curriculum TEXT NOT NULL DEFAULT 'HU'",
        "UPDATE children SET curriculum = country "
        "WHERE curriculum IS NULL",
    )
    for stmt in stmts:
        try:
            with engine.begin() as conn:
                conn.execute(text(stmt))
        except Exception as exc:
            logger.warning(
                "ensure_children_curriculum_column: kihagyva (%s): %s",
                exc.__class__.__name__,
                stmt,
            )


def ensure_vocabulary_topic_id_column() -> None:
    """vocabulary.topic_id oszlop + új unique constraint (child_id, subject, language, topic_id, word_native, word_foreign)."""
    from sqlalchemy import text

    engine = _get_engine()
    try:
        with engine.begin() as conn:
            conn.execute(
                text(
                    "ALTER TABLE vocabulary ADD COLUMN IF NOT EXISTS "
                    "topic_id VARCHAR(100)"
                )
            )
            # Régi constraint eldobása, új létrehozása
            conn.execute(
                text(
                    "ALTER TABLE vocabulary DROP CONSTRAINT IF EXISTS "
                    "uq_vocab_child_subject_words"
                )
            )
            conn.execute(
                text(
                    "ALTER TABLE vocabulary ADD CONSTRAINT uq_vocab_child_subject_words "
                    "UNIQUE (child_id, subject, language, topic_id, word_native, word_foreign)"
                )
            )
    except Exception as exc:
        logger.warning(
            "ensure_vocabulary_topic_id_column: kihagyva (%s): %s",
            exc.__class__.__name__,
            exc,
        )


def ensure_chat_sessions_grade_column() -> None:
    """chat_sessions.grade oszlop hozzáadása (évfolyam szerinti session szétválasztás)."""
    from sqlalchemy import text

    engine = _get_engine()
    try:
        with engine.begin() as conn:
            conn.execute(
                text(
                    "ALTER TABLE chat_sessions ADD COLUMN IF NOT EXISTS "
                    "grade INTEGER"
                )
            )
    except Exception as exc:
        logger.warning(
            "ensure_chat_sessions_grade_column: kihagyva (%s): %s",
            exc.__class__.__name__,
            exc,
        )


def ensure_children_birth_date_column() -> None:
    """birth_date oszlop + régi age → közelítő birth_date migráció."""
    from sqlalchemy import text

    engine = _get_engine()
    with engine.begin() as conn:
        conn.execute(
            text("ALTER TABLE children ADD COLUMN IF NOT EXISTS birth_date DATE")
        )
        conn.execute(
            text("ALTER TABLE children ALTER COLUMN age DROP NOT NULL")
        )
        conn.execute(
            text(
                """
                UPDATE children
                SET birth_date = CURRENT_DATE - (age * INTERVAL '365 days')
                WHERE birth_date IS NULL AND age IS NOT NULL
                """
            )
        )


def ensure_chat_sessions_language_column() -> None:
    """Chat session nyelv – külön előzmény angol / német / spanyol."""
    from sqlalchemy import text

    engine = _get_engine()
    with engine.begin() as conn:
        conn.execute(
            text(
                "ALTER TABLE chat_sessions ADD COLUMN IF NOT EXISTS "
                "language VARCHAR(20) NOT NULL DEFAULT ''"
            )
        )


def ensure_chat_sessions_topic_id_column() -> None:
    """Chat session topic_id – külön előzmény témakörönként."""
    from sqlalchemy import text

    engine = _get_engine()
    with engine.begin() as conn:
        conn.execute(
            text(
                "ALTER TABLE chat_sessions ADD COLUMN IF NOT EXISTS "
                "topic_id VARCHAR(100) NOT NULL DEFAULT ''"
            )
        )


def ensure_child_learning_time_table() -> None:
    """Biztosítja, hogy a child_learning_time tábla létezik."""
    ChildLearningTime.__table__.create(bind=_get_engine(), checkfirst=True)


def ensure_child_progress_extra_columns() -> None:
    """early_placement_attempts, xp, game_level, skin oszlopok hozzáadása.

    Minden ALTER külön, biztonságos tranzakcióban fut: ha egy oszlop
    már létezik vagy az adott DB nem támogatja az IF NOT EXISTS-t (pl. SQLite),
    az NEM gátolja meg az app elindulását.
    """
    from sqlalchemy import text

    statements = (
        "ALTER TABLE child_progress ADD COLUMN IF NOT EXISTS "
        "early_placement_attempts INTEGER NOT NULL DEFAULT 0",
        "ALTER TABLE child_progress ADD COLUMN IF NOT EXISTS "
        "xp INTEGER NOT NULL DEFAULT 0",
        "ALTER TABLE child_progress ADD COLUMN IF NOT EXISTS "
        "game_level INTEGER NOT NULL DEFAULT 1",
        "ALTER TABLE child_progress ADD COLUMN IF NOT EXISTS "
        "coins INTEGER NOT NULL DEFAULT 0",
        "ALTER TABLE child_progress ADD COLUMN IF NOT EXISTS "
        "streak_days INTEGER NOT NULL DEFAULT 0",
        "ALTER TABLE child_progress ADD COLUMN IF NOT EXISTS "
        "streak_last_date DATE",
        "ALTER TABLE child_progress ADD COLUMN IF NOT EXISTS "
        "unlocked_skins VARCHAR(500) NOT NULL DEFAULT 'default'",
        "ALTER TABLE child_progress ADD COLUMN IF NOT EXISTS "
        "active_skin VARCHAR(100) NOT NULL DEFAULT 'default'",
    )

    engine = _get_engine()
    for stmt in statements:
        try:
            with engine.begin() as conn:
                conn.execute(text(stmt))
        except Exception as exc:  # noqa: BLE001
            logger.warning(
                "ensure_child_progress_extra_columns: kihagyva (%s): %s",
                exc.__class__.__name__,
                stmt,
            )


def ensure_topic_scores_extra_columns() -> None:
    """topic_attempts és topic_learning_minutes oszlopok hozzáadása."""
    from sqlalchemy import text

    engine = _get_engine()
    with engine.begin() as conn:
        conn.execute(
            text(
                "ALTER TABLE child_topic_scores ADD COLUMN IF NOT EXISTS "
                "topic_attempts INTEGER NOT NULL DEFAULT 0"
            )
        )
        conn.execute(
            text(
                "ALTER TABLE child_topic_scores ADD COLUMN IF NOT EXISTS "
                "topic_learning_minutes FLOAT NOT NULL DEFAULT 0.0"
            )
        )
        conn.execute(
            text(
                "ALTER TABLE child_topic_scores ADD COLUMN IF NOT EXISTS "
                "pont_jutalom INTEGER NOT NULL DEFAULT 0"
            )
        )


def ensure_password_reset_table() -> None:
    """Biztosítja, hogy a password_reset_tokens tábla létezik (PostgreSQL)."""
    PasswordResetToken.__table__.create(bind=_get_engine(), checkfirst=True)


# ---------------------------------------------------------------------------
# Szülő (parent) műveletek
# ---------------------------------------------------------------------------


def create_parent(email: str, password_hash: str,
                  szuloi_pin: str | None = None,
                  tanterv: str | None = None,
                  megerositesre_var: bool = False) -> int | None:
    """Új szülő létrehozása. Visszaadja az id-t, vagy None ha az email foglalt.

    A `szuloi_pin` MÁR TITKOSÍTVA érkezik – nyers számjegyet ide soha ne adj.

    A `tanterv` ("HU" vagy "ES") AZT RÖGZÍTI, melyik tantervet éri el ez a
    fiók. A két tanterv külön termék: külön előfizetés tartozik hozzájuk.
    Azért itt dől el, a regisztrációkor, mert utólag a leckék és a haladás
    már össze lennének keverve. Üresen hagyva mind a kettő nyitva marad —
    a RÉGI fiókok emiatt maradnak változatlanul.
    """
    db = _session()
    try:
        curr = (tanterv or "").strip().upper()[:2]
        parent = Parent(email=email.strip().lower(), password_hash=password_hash,
                        szuloi_pin=szuloi_pin,
                        csomag_tanterv=curr if curr in ("HU", "ES") else None,
                        megerositesre_var=True if megerositesre_var else None)
        db.add(parent)
        db.commit()
        db.refresh(parent)
        return parent.id
    except IntegrityError:
        db.rollback()
        return None
    finally:
        db.close()


def set_parent_pin(parent_id: int, pin_hash: str | None) -> bool:
    """A szülői PIN beállítása vagy törlése. A hash-t a hívó készíti."""
    db = _session()
    try:
        parent = db.get(Parent, parent_id)
        if not parent:
            return False
        parent.szuloi_pin = pin_hash
        db.commit()
        return True
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def get_parent_by_email(email: str) -> dict[str, Any] | None:
    db = _session()
    try:
        parent = db.scalar(
            select(Parent).where(Parent.email == email.strip().lower())
        )
        return _parent_dict(parent) if parent else None
    finally:
        db.close()


def touch_parent(parent_id: int) -> None:
    """A szülő utolsó aktivitásának frissítése. Hibára SOHA nem dob: a mérés
    nem akadályozhatja meg, hogy valaki használja az appot."""
    if not parent_id:
        return
    try:
        db = _session()
        try:
            p = db.get(Parent, parent_id)
            if p is not None:
                p.last_seen = datetime.now(timezone.utc)
                db.commit()
        finally:
            db.close()
    except Exception:
        logger.warning("touch_parent sikertelen", exc_info=True)


ERTESITES_MODOK = ("napi", "heti", "havi", "ki")
_ERTESITES_NAPOK = {"napi": 1, "heti": 7, "havi": 30}


def szulo_ertesites_beallit(parent_id: int, mod: str) -> bool:
    """A jelentés gyakoriságának beállítása. Ismeretlen értéket elutasít."""
    if mod not in ERTESITES_MODOK:
        return False
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if p is None:
            return False
        p.ertesites = mod
        db.commit()
        return True
    except Exception:
        db.rollback()
        return False
    finally:
        db.close()


def ertesitendo_szulok(ma: date | None = None) -> list[dict[str, Any]]:
    """Kinek jár MA jelentés.

    A küldés napja a REGISZTRÁCIÓ napjához igazodik, nem mindenkinek
    ugyanaznap – így nem megy ki száz levél egyszerre, és belefér a
    szolgáltató napi keretébe.
    """
    ma = ma or datetime.now(timezone.utc).date()
    db = _session()
    try:
        ki: list[dict[str, Any]] = []
        for p in db.scalars(select(Parent)).all():
            mod = (p.ertesites or "heti").strip().lower()
            koz = _ERTESITES_NAPOK.get(mod)
            if not koz:
                continue                       # "ki" vagy ismeretlen
            if p.utolso_ertesites and (ma - p.utolso_ertesites).days < koz:
                continue                       # még nem esedékes
            if not p.utolso_ertesites:
                # Első alkalom: a regisztráció napjához igazítjuk, hogy a
                # küldések szétterüljenek a héten/hónapon belül.
                alap = (p.created_at.date() if p.created_at else ma)
                if koz > 1 and (ma - alap).days % koz != 0:
                    continue
            ki.append({"id": p.id, "email": p.email, "mod": mod,
                       "utolso": p.utolso_ertesites})
        return ki
    finally:
        db.close()


MEGORZES_HONAP = 12   # ennyi ideig őrizzük meg a beszélgetéseket


def regi_beszelgetesek_torlese(honap: int = MEGORZES_HONAP) -> dict[str, int]:
    """A megadott hónapnál régebbi BESZÉLGETÉSEK végleges törlése.

    MIÉRT
        A GDPR nem ír elő konkrét határidőt, de azt igen, hogy ne tároljunk
        többet és tovább, mint amennyi indokolt. Egy gyerek egy évnél
        régebbi chatje már semmire nem kell: a haladást külön táblák
        őrzik, azokhoz NEM nyúlunk.

    MIT NEM TÖRÖL
        Tanulási időt, teszteredményeket, pontokat, kártyákat, szójegyzéket
        — csak és kizárólag a chat_sessions sorokat, és velük (az
        adatbázis CASCADE szabálya szerint) a hozzájuk tartozó üzeneteket.

    Visszaad: hány beszélgetést törölt, és mi volt a határnap.
    """
    hatar = datetime.now(timezone.utc) - timedelta(days=int(honap) * 30)
    db = _session()
    try:
        regiek = db.scalars(
            select(ChatSession).where(ChatSession.created_at < hatar)
        ).all()
        db_szam = 0
        for sor in regiek:
            db.delete(sor)
            db_szam += 1
        db.commit()
        return {"torolt": db_szam, "hatar": hatar.date().isoformat()}
    except Exception:
        db.rollback()
        return {"torolt": 0, "hatar": hatar.date().isoformat()}
    finally:
        db.close()


def osszes_ertesitheto_szulo() -> list[dict[str, Any]]:
    """MINDEN szülő, aki kért értesítést – az esedékességtől függetlenül.

    Kizárólag a PRÓBA-futtatáshoz van: abból derül ki, hogy a levél
    összeáll-e és jó címre menne-e. Valódi küldésre soha nem használjuk,
    mert az szétlőné az ütemezést (mindenki ugyanaznap kapna levelet).
    """
    db = _session()
    try:
        ki: list[dict[str, Any]] = []
        for p in db.scalars(select(Parent)).all():
            mod = (p.ertesites or "heti").strip().lower()
            if mod not in _ERTESITES_NAPOK:
                continue
            ki.append({"id": p.id, "email": p.email, "mod": mod,
                       "utolso": p.utolso_ertesites})
        return ki
    finally:
        db.close()


def ertesites_elkuldve(parent_id: int, nap: date | None = None) -> None:
    """Feljegyzi, hogy ma ment ki jelentés. Enélkül holnap újra kimenne."""
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if p is not None:
            p.utolso_ertesites = nap or datetime.now(timezone.utc).date()
            db.commit()
    except Exception:
        db.rollback()
    finally:
        db.close()


def get_parent_by_id(parent_id: int) -> dict[str, Any] | None:
    db = _session()
    try:
        parent = db.get(Parent, parent_id)
        return _parent_dict(parent) if parent else None
    finally:
        db.close()



# ---------------------------------------------------------------------------
# GDPR: adatkivitel és fióktörlés
#
# Ez nem "szép ha van" funkció: a törléshez való jog (GDPR 17. cikk) és az
# adathordozhatóság (20. cikk) kötelező, és egy hatóság ezt kéri számon
# elsőként. Ezért NEM a rendszer beállításaira bízzuk, hogy a kapcsolódó
# sorok eltűnnek-e: mind a tizenkét táblát KÉZZEL takarítjuk ki, sorrendben.
# ---------------------------------------------------------------------------

# A gyerekhez kötött táblák. Ha új tábla születik, IDE is fel kell venni –
# különben a törlés után árva adat marad a gyerekről.
_GYEREK_TABLAK = (
    Vocabulary, ChildLearningTime, ChildTopicScore,
    ChildUsage, ChildProgress, ChildWallet, ChildCard,
    VarosNapiErme, VarosNapiIdo,
)


def export_parent_data(parent_id: int) -> dict[str, Any]:
    """A szülőről és gyerekeiről tárolt ÖSSZES adat, letölthető alakban.

    Az adathordozhatósághoz kell: a felhasználó bármikor megkaphatja, amit
    róla tárolunk. A jelszó kivonata természetesen nem kerül bele.
    """
    db = _session()
    try:
        szulo = db.get(Parent, parent_id)
        if szulo is None:
            return {}
        ki: dict[str, Any] = {
            "szulo": {"email": szulo.email,
                      "regisztralt": szulo.created_at.isoformat()
                      if szulo.created_at else None},
            "gyerekek": [],
        }
        gyerekek = db.scalars(
            select(Child).where(Child.parent_id == parent_id)).all()
        for gy in gyerekek:
            sor: dict[str, Any] = {
                "nev": gy.name,
                "osztaly": gy.grade,
                "tanterv": gy.curriculum,
                "letrehozva": gy.created_at.isoformat() if gy.created_at else None,
                "beszelgetesek": [],
                "tanulasi_ido": [],
                "sziget_ido": [
                    {"datum": v.nap.isoformat(), "perc": round(v.perc, 1)}
                    for v in db.scalars(select(VarosNapiIdo).where(
                        VarosNapiIdo.child_id == gy.id).order_by(VarosNapiIdo.nap)).all()],
                "eredmenyek": [],
            }
            munkamenetek = db.scalars(
                select(ChatSession).where(ChatSession.child_id == gy.id)).all()
            for m in munkamenetek:
                uzenetek = db.scalars(
                    select(ChatMessage)
                    .where(ChatMessage.session_id == m.id)
                    .order_by(ChatMessage.id)).all()
                sor["beszelgetesek"].append({
                    "tantargy": m.subject,
                    "temakor": m.topic_id,
                    "uzenetek": [{"ki": u.role, "szoveg": u.content}
                                 for u in uzenetek],
                })
            for t in db.scalars(select(ChildLearningTime)
                                .where(ChildLearningTime.child_id == gy.id)).all():
                sor["tanulasi_ido"].append({
                    "datum": t.date.isoformat() if t.date else None,
                    "tantargy": t.subject, "perc": t.minutes})
            for e in db.scalars(select(ChildTopicScore)
                                .where(ChildTopicScore.child_id == gy.id)).all():
                sor["eredmenyek"].append({
                    "tantargy": getattr(e, "subject", None),
                    "temakor": getattr(e, "topic_id", None),
                    "szazalek": getattr(e, "score", None)})
            ki["gyerekek"].append(sor)
        return ki
    finally:
        db.close()


def delete_parent_account(parent_id: int) -> bool:
    """A szülő és MINDEN hozzá tartozó adat végleges törlése.

    Sorrend számít: előbb az üzenetek, mert azok a beszélgetéshez kötődnek,
    és csak a végén maga a szülő. Egyetlen tranzakció – ha bármi elhasal,
    semmi nem törlődik, és nem marad félig üres fiók.
    """
    db = _session()
    try:
        gyerek_idk = list(db.scalars(
            select(Child.id).where(Child.parent_id == parent_id)).all())

        if gyerek_idk:
            munkamenet_idk = list(db.scalars(
                select(ChatSession.id)
                .where(ChatSession.child_id.in_(gyerek_idk))).all())
            if munkamenet_idk:
                db.execute(delete(ChatMessage).where(
                    ChatMessage.session_id.in_(munkamenet_idk)))
            db.execute(delete(ChatSession).where(
                ChatSession.child_id.in_(gyerek_idk)))
            for tabla in _GYEREK_TABLAK:
                db.execute(delete(tabla).where(tabla.child_id.in_(gyerek_idk)))
            db.execute(delete(Child).where(Child.parent_id == parent_id))

        db.execute(delete(PasswordResetToken).where(
            PasswordResetToken.parent_id == parent_id))
        eredmeny = db.execute(delete(Parent).where(Parent.id == parent_id))
        db.commit()
        logger.info("Fiok torolve: parent_id=%s, gyerekek=%s",
                    parent_id, len(gyerek_idk))
        return bool(eredmeny.rowcount)
    except Exception:
        db.rollback()
        logger.exception("Fioktorles sikertelen: parent_id=%s", parent_id)
        return False
    finally:
        db.close()


# ---------------------------------------------------------------------------
# Gyerek (child) műveletek
# ---------------------------------------------------------------------------


def create_child(
    parent_id: int,
    name: str,
    birth_date: date,
    grade: str,
    country: str,
    region: str | None,
    curriculum: str = "HU",
    *,
    grade_hu: int | None = None,
    grade_es: int | None = None,
    gyerek_neme: str | None = None,
    kabala_nev: str | None = None,
) -> int:
    db = _session()
    try:
        g_hu = grade_hu
        if g_hu is None:
            try:
                g_hu = int(grade)
            except (ValueError, TypeError):
                g_hu = 1
        g_es = grade_es
        if g_es is None:
            try:
                g_es = min(int(grade), 6)
            except (ValueError, TypeError):
                g_es = 1
        child = Child(
            parent_id=parent_id,
            name=name.strip(),
            birth_date=birth_date,
            age=child_age_from_birth(birth_date),
            grade=grade.strip(),
            grade_hu=g_hu,
            grade_es=g_es,
            country=country,
            curriculum=curriculum,
            region=region,
            kabala_nev=((kabala_nev or "").strip()[:30] or None),
            gyerek_neme=(gyerek_neme
                         if gyerek_neme in ("fiu", "lany", "robot", "robot_kep")
                         else None),
        )
        db.add(child)
        db.commit()
        db.refresh(child)
        return child.id
    finally:
        db.close()


def update_child(
    child_id: int,
    parent_id: int,
    *,
    name: str,
    birth_date: date,
    grade: str,
    country: str,
    region: str | None,
    curriculum: str = "HU",
    grade_hu: int | None = None,
    grade_es: int | None = None,
    voice_gender_hu: str | None = None,
    voice_gender_es: str | None = None,
    gyerek_neme: str | None = None,
    kabala_nev: str | None = None,
) -> bool:
    """Gyerek profil szerkesztése – csak a megadott szülő gyerekéhez."""
    db = _session()
    try:
        child = db.scalar(
            select(Child).where(
                Child.id == child_id,
                Child.parent_id == parent_id,
            )
        )
        if not child:
            return False
        child.name = name.strip()
        child.birth_date = birth_date
        child.age = child_age_from_birth(birth_date)
        child.grade = grade.strip()
        if grade_hu is not None:
            child.grade_hu = grade_hu
        if grade_es is not None:
            child.grade_es = grade_es
        child.country = country
        child.curriculum = curriculum
        child.region = region
        if voice_gender_hu in ("female", "male"):
            child.voice_gender_hu = voice_gender_hu
        if voice_gender_es in ("female", "male"):
            child.voice_gender_es = voice_gender_es
        # Üres érték = „nem adom meg"; ilyenkor törlődik a korábbi választás.
        if kabala_nev is not None:
            child.kabala_nev = (kabala_nev or "").strip()[:30] or None
        if gyerek_neme is not None:
            child.gyerek_neme = (
                gyerek_neme
                if gyerek_neme in ("fiu", "lany", "robot", "robot_kep")
                else None)
        db.commit()
        return True
    finally:
        db.close()


def update_child_curriculum(
    child_id: int,
    parent_id: int,
    curriculum: str,
) -> bool:
    """Gyerek tanterv oszlopának frissítése (kapcsoló állításakor)."""
    db = _session()
    try:
        child = db.scalar(
            select(Child).where(Child.id == child_id, Child.parent_id == parent_id)
        )
        if not child:
            return False
        child.curriculum = curriculum
        db.commit()
        return True
    finally:
        db.close()


def get_children_for_parent(parent_id: int) -> list[dict[str, Any]]:
    db = _session()
    try:
        children = db.scalars(
            select(Child)
            .where(Child.parent_id == parent_id)
            .order_by(Child.created_at.desc())
        ).all()
        return [_child_dict(c) for c in children]
    finally:
        db.close()


def get_child_by_id(child_id: int, parent_id: int) -> dict[str, Any] | None:
    """Gyerek profil lekérése – csak a megadott szülőhöz tartozó rekord."""
    db = _session()
    try:
        child = db.scalar(
            select(Child).where(Child.id == child_id, Child.parent_id == parent_id)
        )
        return _child_dict(child) if child else None
    finally:
        db.close()


def promote_child_grade(child_id: int, parent_id: int, curriculum: str) -> dict[str, Any] | None:
    """Automatikus osztálylépés egy tantervben (grade_hu++ vagy grade_es++).
    Visszaadja a frissített child dict-et, vagy None-t ha nem található."""
    db = _session()
    try:
        child = db.scalar(
            select(Child).where(Child.id == child_id, Child.parent_id == parent_id)
        )
        if not child:
            return None
        curr = (curriculum or "").upper()
        if curr == "ES":
            old = child.grade_es or 1
            new = min(old + 1, 6)
            child.grade_es = new
            if str(child.grade) == str(old):
                child.grade = str(new)
            child.curriculum = "ES"
        else:
            old = child.grade_hu or 1
            new = min(old + 1, 8)
            child.grade_hu = new
            if str(child.grade) == str(old):
                child.grade = str(new)
            child.curriculum = "HU"
        db.commit()
        db.refresh(child)
        return _child_dict(child)
    finally:
        db.close()


# ---------------------------------------------------------------------------
# Jelszó-visszaállítás
# ---------------------------------------------------------------------------


def create_password_reset_token(parent_id: int) -> str:
    """Új visszaállító token; visszaadja a nyers tokent (e-mail linkhez)."""
    ensure_password_reset_table()
    expires_at = datetime.now(timezone.utc) + timedelta(hours=RESET_TOKEN_HOURS)

    db = _session()
    try:
        for _ in range(3):
            token = secrets.token_urlsafe(32)
            token_hash = _hash_token(token)
            try:
                db.execute(
                    delete(PasswordResetToken).where(
                        PasswordResetToken.parent_id == parent_id,
                        PasswordResetToken.used_at.is_(None),
                    )
                )
                db.add(
                    PasswordResetToken(
                        parent_id=parent_id,
                        token_hash=token_hash,
                        expires_at=expires_at,
                    )
                )
                db.commit()
                return token
            except IntegrityError:
                db.rollback()

        raise RuntimeError("Nem sikerült visszaállító tokent létrehozni")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def get_password_reset_by_token(token: str) -> dict[str, Any] | None:
    db = _session()
    try:
        row = db.execute(
            select(PasswordResetToken, Parent.email)
            .join(Parent, Parent.id == PasswordResetToken.parent_id)
            .where(
                PasswordResetToken.token_hash == _hash_token(token),
                PasswordResetToken.used_at.is_(None),
                PasswordResetToken.expires_at > func.now(),
            )
        ).first()
        if not row:
            return None
        reset_token, email = row
        return {
            "id": reset_token.id,
            "parent_id": reset_token.parent_id,
            "token_hash": reset_token.token_hash,
            "expires_at": reset_token.expires_at,
            "used_at": reset_token.used_at,
            "created_at": reset_token.created_at,
            "email": email,
        }
    finally:
        db.close()


def mark_reset_token_used(token_id: int) -> None:
    db = _session()
    try:
        reset_token = db.get(PasswordResetToken, token_id)
        if reset_token:
            reset_token.used_at = datetime.now(timezone.utc)
            db.commit()
    finally:
        db.close()


def email_megerosit(parent_id: int) -> bool:
    """A szülő megnyomta a levélben lévő linket (vagy jelszót állított be e-mailből)."""
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if not p:
            return False
        p.megerositesre_var = None
        db.commit()
        return True
    except Exception:                                      # pragma: no cover
        db.rollback()
        logger.exception("email_megerosit hiba")
        return False
    finally:
        db.close()


def meg_nem_erositett_ujra(parent_id: int, password_hash: str, szuloi_pin: str | None) -> bool:
    """Ugyanazzal a címmel újra regisztrált, de még nem erősítette meg: a régi
    (soha be nem lépett) adatokat felülírjuk – így egy elgépelt vagy idegen
    regisztráció nem zárja ki a cím valódi tulajdonosát."""
    db = _session()
    try:
        p = db.get(Parent, parent_id)
        if not p or not p.megerositesre_var:
            return False
        p.password_hash = password_hash
        p.szuloi_pin = szuloi_pin
        db.commit()
        return True
    except Exception:                                      # pragma: no cover
        db.rollback()
        logger.exception("meg_nem_erositett_ujra hiba")
        return False
    finally:
        db.close()


def update_parent_password(parent_id: int, password_hash: str) -> None:
    db = _session()
    try:
        parent = db.get(Parent, parent_id)
        if parent:
            parent.password_hash = password_hash
            db.commit()
    finally:
        db.close()


# ---------------------------------------------------------------------------
# Chat és haladás
# ---------------------------------------------------------------------------


def _chat_session_dict(row: ChatSession) -> dict[str, Any]:
    return {
        "id": row.id,
        "child_id": row.child_id,
        "subject": row.subject,
        "language": row.language or "",
        "topic_id": row.topic_id or "",
        "grade": row.grade,
        "curriculum_position": row.curriculum_position or {},
        "created_at": row.created_at,
    }


def _chat_message_dict(row: ChatMessage) -> dict[str, Any]:
    nyers = getattr(row, "feladat", None)
    feladat = None
    if nyers:
        try:
            feladat = json.loads(nyers)
        except Exception:
            feladat = None
    return {
        "id": row.id,
        "session_id": row.session_id,
        "role": row.role,
        "content": row.content,
        "feladat": feladat,
        "created_at": row.created_at,
    }


def _progress_dict(row: ChildProgress) -> dict[str, Any]:
    return {
        "id": row.id,
        "child_id": row.child_id,
        "subject": row.subject,
        "topics_completed": list(row.topics_completed or []),
        "last_position": row.last_position,
        "level": row.level,
        "early_placement_attempts": row.early_placement_attempts,
        "updated_at": row.updated_at,
        "xp": row.xp,
        "game_level": row.game_level,
        "coins": getattr(row, "coins", 0) or 0,
        "streak_days": getattr(row, "streak_days", 0) or 0,
        "streak_last_date": getattr(row, "streak_last_date", None),
        "unlocked_skins": getattr(row, "unlocked_skins", None) or "default",
        "active_skin": getattr(row, "active_skin", None) or "default",
    }


def get_or_create_chat_session(
    child_id: int,
    subject: str,
    *,
    language: str = "",
    topic_id: str = "",
    grade: int | None = None,
    curriculum_position: dict | None = None,
    force_new: bool = False,
) -> dict[str, Any]:
    lang_key = (language or "").strip().lower()
    tpid = topic_id.strip() if topic_id else ""
    db = _session()
    try:
        if not force_new:
            stmt = (
                select(ChatSession)
                .where(
                    ChatSession.child_id == child_id,
                    ChatSession.subject == subject,
                    ChatSession.language == lang_key,
                    ChatSession.topic_id == tpid,
                )
                .order_by(ChatSession.created_at.desc())
            )
            if grade is not None:
                stmt = stmt.where(ChatSession.grade == grade)
            row = db.scalar(stmt)
            if row:
                if curriculum_position and row.curriculum_position != curriculum_position:
                    row.curriculum_position = curriculum_position
                    db.commit()
                return _chat_session_dict(row)

        row = ChatSession(
            child_id=child_id,
            subject=subject,
            language=lang_key,
            topic_id=tpid,
            grade=grade,
            curriculum_position=curriculum_position or {},
        )
        db.add(row)
        db.commit()
        db.refresh(row)
        return _chat_session_dict(row)
    finally:
        db.close()


def get_chat_session_for_child(
    session_id: int,
    child_id: int,
    subject: str,
    *,
    language: str = "",
) -> dict[str, Any] | None:
    """Chat session ellenőrzése küldéskor (child + tantárgy + nyelv)."""
    lang_key = (language or "").strip().lower()
    db = _session()
    try:
        row = db.scalar(
            select(ChatSession).where(
                ChatSession.id == session_id,
                ChatSession.child_id == child_id,
                ChatSession.subject == subject,
                ChatSession.language == lang_key,
            )
        )
        return _chat_session_dict(row) if row else None
    finally:
        db.close()


def update_chat_session_position(session_id: int, position: dict) -> None:
    db = _session()
    try:
        row = db.get(ChatSession, session_id)
        if row:
            row.curriculum_position = position
            db.commit()
    finally:
        db.close()


def get_chat_messages(session_id: int, *, limit: int = 20) -> list[dict[str, Any]]:
    db = _session()
    try:
        rows = db.scalars(
            select(ChatMessage)
            .where(ChatMessage.session_id == session_id)
            .order_by(ChatMessage.created_at.desc())
            .limit(limit)
        ).all()
        ordered = list(reversed(rows))
        return [_chat_message_dict(m) for m in ordered]
    finally:
        db.close()


def add_chat_message(session_id: int, role: str, content: str,
                     feladat: dict | None = None) -> dict[str, Any]:
    db = _session()
    try:
        msg = ChatMessage(session_id=session_id, role=role, content=content.strip(),
                          feladat=json.dumps(feladat, ensure_ascii=False) if feladat else None)
        db.add(msg)
        db.commit()
        db.refresh(msg)
        return _chat_message_dict(msg)
    finally:
        db.close()


def replace_first_assistant_message(session_id: int, new_content: str) -> bool:
    """Lecseréli a session első assistant üzenetének tartalmát (pl. üdvözlő nyelvének javítása)."""
    db = _session()
    try:
        msg = db.scalar(
            select(ChatMessage)
            .where(ChatMessage.session_id == session_id, ChatMessage.role == "assistant")
            .order_by(ChatMessage.created_at.asc())
        )
        if msg is not None:
            msg.content = new_content.strip()
            db.commit()
            return True
        return False
    finally:
        db.close()


def get_child_progress(child_id: int, subject: str) -> dict[str, Any] | None:
    db = _session()
    try:
        row = db.scalar(
            select(ChildProgress).where(
                ChildProgress.child_id == child_id,
                ChildProgress.subject == subject,
            )
        )
        return _progress_dict(row) if row else None
    finally:
        db.close()


def get_or_create_child_progress(
    child_id: int,
    subject: str,
    *,
    last_position: str | None = None,
) -> dict[str, Any]:
    db = _session()
    try:
        row = db.scalar(
            select(ChildProgress).where(
                ChildProgress.child_id == child_id,
                ChildProgress.subject == subject,
            )
        )
        if row:
            return _progress_dict(row)

        row = ChildProgress(
            child_id=child_id,
            subject=subject,
            topics_completed=[],
            last_position=last_position,
            level=0,
        )
        db.add(row)
        db.commit()
        db.refresh(row)
        return _progress_dict(row)
    finally:
        db.close()


def update_child_progress(
    child_id: int,
    subject: str,
    *,
    topics_completed: list[str] | None = None,
    last_position: str | None = None,
    level: int | None = None,
    xp: int | None = None,
    game_level: int | None = None,
    coins: int | None = None,
    streak_days: int | None = None,
    streak_last_date: date | None = None,
    unlocked_skins: str | None = None,
    active_skin: str | None = None,
) -> dict[str, Any]:
    db = _session()
    try:
        row = db.scalar(
            select(ChildProgress).where(
                ChildProgress.child_id == child_id,
                ChildProgress.subject == subject,
            )
        )
        if not row:
            row = ChildProgress(
                child_id=child_id,
                subject=subject,
                topics_completed=topics_completed or [],
                last_position=last_position,
                level=level if level is not None else 0,
                xp=xp if xp is not None else 0,
                game_level=game_level if game_level is not None else 1,
                coins=coins if coins is not None else 0,
                streak_days=streak_days if streak_days is not None else 0,
                streak_last_date=streak_last_date,
                unlocked_skins=unlocked_skins if unlocked_skins is not None else "default",
                active_skin=active_skin if active_skin is not None else "default",
            )
            db.add(row)
        else:
            if topics_completed is not None:
                row.topics_completed = topics_completed
            if last_position is not None:
                row.last_position = last_position
            if level is not None:
                row.level = level
            if xp is not None:
                row.xp = xp
            if game_level is not None:
                row.game_level = game_level
            if coins is not None:
                row.coins = coins
            if streak_days is not None:
                row.streak_days = streak_days
            if streak_last_date is not None:
                row.streak_last_date = streak_last_date
            if unlocked_skins is not None:
                row.unlocked_skins = unlocked_skins
            if active_skin is not None:
                row.active_skin = active_skin
            row.updated_at = datetime.now(timezone.utc)
        db.commit()
        db.refresh(row)
        return _progress_dict(row)
    finally:
        db.close()


def increment_early_placement_attempts(child_id: int, subject: str) -> int:
    """Növeli a korai szintfelmérő próbálkozások számát. Visszaadja az új értéket."""
    db = _session()
    try:
        row = db.scalar(
            select(ChildProgress).where(
                ChildProgress.child_id == child_id,
                ChildProgress.subject == subject,
            )
        )
        if not row:
            row = ChildProgress(
                child_id=child_id,
                subject=subject,
                topics_completed=[],
                level=0,
            )
            db.add(row)
        row.early_placement_attempts = (row.early_placement_attempts or 0) + 1
        db.commit()
        return row.early_placement_attempts
    except Exception:
        db.rollback()
        return 0
    finally:
        db.close()


def _topic_score_dict(row: ChildTopicScore) -> dict[str, Any]:
    return {
        "topic_id": row.topic_id,
        "topic_name": row.topic_name,
        "score": row.score,
        "passed": row.passed,
        "completed_at": row.completed_at.isoformat() if row.completed_at else None,
        "topic_attempts": row.topic_attempts,
        "topic_learning_minutes": row.topic_learning_minutes,
        "pont_jutalom": getattr(row, "pont_jutalom", 0) or 0,
        "teszt_hibak": getattr(row, "teszt_hibak", None) or "",
    }


def bump_topic_reward(child_id: int, subject: str, grade: int,
                      topic_id: str) -> int:
    """Megjelöli, hogy ebből a témakörből most pont járt.

    Visszaadja, hogy a NÖVELÉS ELŐTT hányszor kapott már pontot – ebből
    tudja a hívó, hogy ez az első teljesítés (0) vagy már ismétlés.
    """
    db = _session()
    try:
        row = db.scalar(
            select(ChildTopicScore).where(
                ChildTopicScore.child_id == child_id,
                ChildTopicScore.subject == subject,
                ChildTopicScore.grade == grade,
                ChildTopicScore.topic_id == topic_id,
            )
        )
        if row is None:
            return 0
        elozo = row.pont_jutalom or 0
        row.pont_jutalom = elozo + 1
        db.commit()
        return elozo
    finally:
        db.close()


def get_topic_scores(
    child_id: int, subject: str, grade: int
) -> dict[str, dict[str, Any]]:
    """topic_id -> {score, passed, completed_at, topic_name}."""
    db = _session()
    try:
        rows = db.scalars(
            select(ChildTopicScore).where(
                ChildTopicScore.child_id == child_id,
                ChildTopicScore.subject == subject,
                ChildTopicScore.grade == grade,
            )
        ).all()
        return {r.topic_id: _topic_score_dict(r) for r in rows}
    finally:
        db.close()


def get_child_topic_history(
    child_id: int, subject: str, grade: int
) -> list[dict[str, Any]]:
    """A diák eddigi témakör-eredményei (szűrve child_id + subject + grade).
    completed_at szerint rendezve. Üres lista, ha nincs adat."""
    db = _session()
    try:
        rows = db.scalars(
            select(ChildTopicScore)
            .where(
                ChildTopicScore.child_id == child_id,
                ChildTopicScore.subject == subject,
                ChildTopicScore.grade == grade,
            )
            .order_by(ChildTopicScore.completed_at.asc().nullsfirst())
        ).all()
        return [_topic_score_dict(r) for r in rows]
    finally:
        db.close()


def get_topic_score(child_id: int, subject: str, grade: int, topic_id: str) -> dict[str, Any] | None:
    """Egyetlen témakör score dictje, vagy None ha nincs még eredmény."""
    db = _session()
    try:
        row = db.scalar(
            select(ChildTopicScore).where(
                ChildTopicScore.child_id == child_id,
                ChildTopicScore.subject == subject,
                ChildTopicScore.grade == grade,
                ChildTopicScore.topic_id == topic_id,
            )
        )
        return _topic_score_dict(row) if row else None
    finally:
        db.close()


def save_topic_test_result(
    child_id: int,
    subject: str,
    grade: int,
    topic_id: str,
    topic_name: str,
    score: int,
    *,
    pass_threshold: int = 70,
    topic_learning_minutes: float = 0.0,
    hibak: str | None = None,
) -> dict[str, Any]:
    passed = score >= pass_threshold
    now = datetime.now(timezone.utc)
    db = _session()
    try:
        row = db.scalar(
            select(ChildTopicScore).where(
                ChildTopicScore.child_id == child_id,
                ChildTopicScore.subject == subject,
                ChildTopicScore.grade == grade,
                ChildTopicScore.topic_id == topic_id,
            )
        )
        if row:
            row.score = score
            row.passed = passed
            row.topic_name = topic_name
            row.completed_at = now
            row.topic_attempts = (row.topic_attempts or 0) + 1
            row.topic_learning_minutes = topic_learning_minutes
            row.teszt_hibak = hibak or None
        else:
            row = ChildTopicScore(
                child_id=child_id,
                subject=subject,
                grade=grade,
                topic_id=topic_id,
                topic_name=topic_name,
                score=score,
                passed=passed,
                completed_at=now,
                topic_attempts=1,
                topic_learning_minutes=topic_learning_minutes,
                teszt_hibak=hibak or None,
            )
            db.add(row)
        db.commit()
        db.refresh(row)
        return _topic_score_dict(row)
    finally:
        db.close()


def _vocabulary_dict(row: Vocabulary) -> dict[str, Any]:
    return {
        "id": row.id,
        "child_id": row.child_id,
        "subject": row.subject,
        "language": row.language,
        "topic_id": row.topic_id,
        "word_native": row.word_native,
        "word_foreign": row.word_foreign,
        "learned_at": row.learned_at,
    }


def get_vocabulary(
    child_id: int,
    subject: str,
    *,
    language: str | None = None,
    topic_id: str | None = None,
) -> list[dict[str, Any]]:
    db = _session()
    try:
        stmt = select(Vocabulary).where(
            Vocabulary.child_id == child_id,
            Vocabulary.subject == subject,
        )
        if language:
            stmt = stmt.where(Vocabulary.language == language)
        if topic_id is not None:
            stmt = stmt.where(Vocabulary.topic_id == topic_id)
        rows = db.scalars(
            stmt.order_by(Vocabulary.word_native.asc())
        ).all()
        return [_vocabulary_dict(r) for r in rows]
    finally:
        db.close()


def add_vocabulary_word(
    child_id: int,
    subject: str,
    *,
    language: str,
    word_native: str,
    word_foreign: str,
    topic_id: str | None = None,
) -> dict[str, Any] | None:
    """Új szó hozzáadása – None ha már létezik."""
    native = word_native.strip()
    foreign = word_foreign.strip()
    if not native or not foreign:
        return None

    db = _session()
    try:
        existing = db.scalar(
            select(Vocabulary).where(
                Vocabulary.child_id == child_id,
                Vocabulary.subject == subject,
                Vocabulary.language == (language or "").strip().lower(),
                Vocabulary.topic_id == topic_id,
                Vocabulary.word_native == native,
                Vocabulary.word_foreign == foreign,
            )
        )
        if existing:
            return None

        row = Vocabulary(
            child_id=child_id,
            subject=subject,
            language=(language or "").strip().lower(),
            topic_id=topic_id,
            word_native=native,
            word_foreign=foreign,
        )
        db.add(row)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            return None
        db.refresh(row)
        return _vocabulary_dict(row)
    finally:
        db.close()


# ---------------------------------------------------------------------------
# Tanulási idő (child_learning_time)
# ---------------------------------------------------------------------------


def start_learning_session(
    child_id: int,
    subject: str,
    topic_id: str | None = None,
    mode: str | None = None,
    grade: int | None = None,
    keszulek: str | None = None,
) -> dict[str, Any] | None:
    """Rögzíti a tanulási session kezdetét. Visszaadja a session adatait."""
    db = _session()
    try:
        now = datetime.now(timezone.utc)
        row = ChildLearningTime(
            child_id=child_id,
            subject=subject,
            topic_id=topic_id,
            grade=grade,
            date=now.date(),
            minutes=0.0,
            session_start=now,
            utolso_lepes=now,
            szerver_perc=0.0,
            mode=(mode or None),
            keszulek=(keszulek or None),
        )
        db.add(row)
        db.commit()
        db.refresh(row)
        return {
            "id": row.id,
            "child_id": row.child_id,
            "subject": row.subject,
            "topic_id": row.topic_id,
            "date": row.date.isoformat(),
            "minutes": row.minutes,
            "session_start": row.session_start.isoformat(),
            "session_end": row.session_end.isoformat() if row.session_end else None,
            "mode": row.mode,
            "keszulek": row.keszulek,
        }
    except Exception:
        db.rollback()
        return None
    finally:
        db.close()


def end_learning_session(session_id: int, minutes: float,
                         parent_id: int | None = None) -> bool:
    """Zárja a tanulási session-t a pontos percekkel.

    VÉDELEM (2026-11-06): a percet a böngésző küldi, ezért a szerver
    ellenőrzi. (1) Csak a SAJÁT gyereke órájához írhat a szülő. (2) Nem lehet
    több, mint az óra kezdete óta eltelt idő (+1 perc ráhagyás). (3) Egy kéréssel
    legfeljebb 3,5 percet csökkenhet (a tétlen percek levonása), így a keretet
    nem lehet egy hamis kéréssel nullára „visszatekerni”."""
    db = _session()
    try:
        row = db.get(ChildLearningTime, session_id)
        if not row:
            return False
        if parent_id is not None:
            gyerek = db.get(Child, row.child_id)
            if not gyerek or gyerek.parent_id != parent_id:
                return False
        now = datetime.now(timezone.utc)
        kezd = row.session_start
        if kezd is not None and kezd.tzinfo is None:
            kezd = kezd.replace(tzinfo=timezone.utc)
        if kezd is not None:
            minutes = min(float(minutes), (now - kezd).total_seconds() / 60.0 + 1.0)
        # Legfeljebb 3,5 percet csökkenhet: ennyit von le a böngésző, amikor
        # a tétlenség után kiveszi a tétlen perceket (chat.html).
        minutes = max(float(minutes), float(row.minutes or 0.0) - 3.5,
                      float(row.szerver_perc or 0.0), 0.0)
        row.session_end = now
        row.minutes = round(minutes, 1)
        db.commit()
        return True
    except Exception:
        db.rollback()
        return False
    finally:
        db.close()


def napi_erme_ad(session_id: int, perc_hatar: float, erme: int) -> int:
    """A nap első valódi tanulásáért járó érme – ha most érte el a határt.

    Az óra tantárgyából MA összegyűlt perceket nézi. Ha elérik a `perc_hatar`-t,
    és ma ebből a tantárgyból még nem járt érme, megjegyzi az óra sorában és
    jóváírja. Visszaadja a jóváírt érmét (0, ha most nem járt)."""
    db = _session()
    try:
        ora = db.get(ChildLearningTime, session_id)
        if not ora:
            return 0
        sorok = db.scalars(select(ChildLearningTime).where(
            ChildLearningTime.child_id == ora.child_id,
            ChildLearningTime.date == ora.date,
            ChildLearningTime.subject == ora.subject)).all()
        if sum(float(r.minutes or 0.0) for r in sorok) < perc_hatar:
            return 0
        if any(int(r.napi_erme or 0) > 0 for r in sorok):
            return 0
        gyerek = ora.child_id
        ora.napi_erme = int(erme)
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
    add_coins_wallet(gyerek, int(erme))
    return int(erme)


def varos_napi_erme_ad(child_id: int, feladat: str, erme: int, perc_hatar: float) -> int | None:
    """Kis érme a város napi feladatáért: naponta és feladatonként EGYSZER.

    Csak akkor jár, ha a gyerek ma már tényleg tanult legalább `perc_hatar`
    percet – a tanulás van elöl, a játék utána. None: ma még nem tanult eleget
    (később újra lehet kérni). 0: ma ezért már kapott. Egyébként a kapott érme."""
    if get_learning_time_today(child_id) < perc_hatar:
        return None
    db = _session()
    try:
        db.add(VarosNapiErme(child_id=child_id, nap=date.today(), feladat=feladat, erme=int(erme)))
        db.commit()
    except IntegrityError:
        db.rollback()
        return 0
    finally:
        db.close()
    add_coins_wallet(child_id, int(erme))
    return int(erme)


VAROS_IDO_NAP = 60  # ennyi nap után törlődik


def varos_ido_ad(child_id: int, mp: float) -> None:
    """Hozzáad legfeljebb 75 másodpercet a mai szigetidőhöz (a böngésző percenként küldi)."""
    perc = max(0.0, min(75.0, float(mp))) / 60.0
    if perc <= 0:
        return
    for _ in range(2):
        db = _session()
        try:
            r = db.execute(update(VarosNapiIdo).where(
                VarosNapiIdo.child_id == child_id, VarosNapiIdo.nap == date.today(),
                VarosNapiIdo.perc < 1440).values(perc=VarosNapiIdo.perc + perc))
            if not r.rowcount:
                db.add(VarosNapiIdo(child_id=child_id, nap=date.today(), perc=perc))
            db.commit()
            return
        except IntegrityError:
            db.rollback()  # egyszerre két kérés hozta létre a sort: újra, most már növeljük
        finally:
            db.close()


def varos_ido_osszeg(parent_id: int, napok: int) -> dict[int, float]:
    """Gyerekenként a szigeten töltött percek az elmúlt `napok` napban (a mai is)."""
    db = _session()
    try:
        tol = date.today() - timedelta(days=max(1, int(napok)) - 1)
        sorok = db.execute(
            select(VarosNapiIdo.child_id, func.sum(VarosNapiIdo.perc))
            .join(Child, Child.id == VarosNapiIdo.child_id)
            .where(Child.parent_id == parent_id, VarosNapiIdo.nap >= tol)
            .group_by(VarosNapiIdo.child_id)).all()
        return {int(k): float(p or 0) for k, p in sorok}
    finally:
        db.close()


def varos_ido_torlese() -> int:
    """A 60 napnál régebbi szigetidők törlése (a napi takarítás hívja)."""
    db = _session()
    try:
        r = db.execute(delete(VarosNapiIdo).where(
            VarosNapiIdo.nap < date.today() - timedelta(days=VAROS_IDO_NAP)))
        db.commit()
        return int(r.rowcount or 0)
    except Exception:
        db.rollback()
        return 0
    finally:
        db.close()


def get_learning_time_today(
    child_id: int, subject: str | None = None
) -> float:
    """Visszaadja a mai tanulási percek összegét (opcionálisan tantárgyra szűrve)."""
    db = _session()
    try:
        today = date.today()
        q = select(ChildLearningTime).where(
            ChildLearningTime.child_id == child_id,
            ChildLearningTime.date == today,
        )
        if subject:
            q = q.where(ChildLearningTime.subject == subject)
        rows = db.scalars(q).all()
        return round(sum(r.minutes for r in rows), 1)
    finally:
        db.close()


def get_learning_time_today_for_date(
    child_id: int, target_date: date
) -> float:
    """Visszaadja a megadott nap tanulási perceinek összegét (tantárgytól függetlenül)."""
    db = _session()
    try:
        q = select(ChildLearningTime).where(
            ChildLearningTime.child_id == child_id,
            ChildLearningTime.date == target_date,
        )
        rows = db.scalars(q).all()
        return round(sum(r.minutes for r in rows), 1)
    finally:
        db.close()


def get_learning_time_weekly(
    child_id: int, subject: str
) -> list[dict[str, Any]]:
    """Heti bontás: hét napjai 0-6 (H=0, V=6), perc összeg."""
    db = _session()
    try:
        today = date.today()
        # hétfő = 0, vasárnap = 6
        monday = today - timedelta(days=today.weekday())
        sunday = monday + timedelta(days=6)

        q = select(ChildLearningTime).where(
            ChildLearningTime.child_id == child_id,
            ChildLearningTime.subject == subject,
            ChildLearningTime.date >= monday,
            ChildLearningTime.date <= sunday,
        )
        rows = db.scalars(q).all()
        day_minutes = {i: 0.0 for i in range(7)}
        for r in rows:
            dow = r.date.weekday()  # 0=H
            day_minutes[dow] = round(day_minutes[dow] + r.minutes, 1)
        return [
            {"day": i, "minutes": day_minutes[i]} for i in range(7)
        ]
    finally:
        db.close()


def get_learning_time_summary(child_id: int) -> list[dict[str, Any]]:
    """Összesítés tantárgyanként (mai + heti + összes perc)."""
    db = _session()
    try:
        q = select(ChildLearningTime).where(
            ChildLearningTime.child_id == child_id,
        )
        rows = db.scalars(q).all()
        today = date.today()
        monday = today - timedelta(days=today.weekday())

        subjects: dict[str, dict[str, float]] = {}
        for r in rows:
            subj = r.subject
            if subj not in subjects:
                subjects[subj] = {"today": 0.0, "week": 0.0, "total": 0.0}
            subjects[subj]["total"] = round(
                subjects[subj]["total"] + r.minutes, 1
            )
            if r.date == today:
                subjects[subj]["today"] = round(
                    subjects[subj]["today"] + r.minutes, 1
                )
            if monday <= r.date <= today:
                subjects[subj]["week"] = round(
                    subjects[subj]["week"] + r.minutes, 1
                )

        return [
            {"subject": s, **v} for s, v in subjects.items()
        ]
    finally:
        db.close()


def get_learning_time_total(child_id: int, subject: str) -> float:
    """Visszaadja a tantárgyhoz tartozó összes tanulási percet."""
    db = _session()
    try:
        q = select(ChildLearningTime).where(
            ChildLearningTime.child_id == child_id,
            ChildLearningTime.subject == subject,
        )
        rows = db.scalars(q).all()
        return round(sum(r.minutes for r in rows), 1)
    finally:
        db.close()


def _tanulas_targy_kulcsok(subject: str) -> list[str]:
    """A tanulási idő tárgy-kulcsának minden érvényes alakja.

    MIÉRT KELL EZ
        A tanulási időt a /api/learning/start a NYERS tárgynévvel menti
        ("Matematika_1_4.json"), a haladás és a teszt kapuja viszont a
        haladás-kulccsal kérdezi ("Matematika_1_4.json@HU"). Két külön
        kulcs ugyanarra a dologra — ezért a témakörre eső tanulási idő
        MINDIG nulla volt, a 60 perces várakozás soha nem telt le, és a
        témakör véglegesen bezárult.

        Itt mind a két alakot elfogadjuk, így a régi adat sem vész el.
    """
    s = (subject or "").strip()
    if not s:
        return []
    kulcsok = [s]
    if "@" in s:
        alap = s.split("@", 1)[0]
        if alap and alap not in kulcsok:
            kulcsok.append(alap)
    # fix257: NYELVÓRÁN a haladás-kulcs „fájl::angol@HU”, a tanulási időt
    # viszont a /api/learning/start a nyers fájlnévvel menti
    # („elo_idegen_nyelv_5-8.json”). Ezért a nyelvórák ideje MINDIG nulla
    # volt („Még 179 perc” 20 perc tanulás után is). A nyers név is számít.
    if "::" in s:
        nyers = s.split("::", 1)[0]
        if nyers and nyers not in kulcsok:
            kulcsok.append(nyers)
    return kulcsok


def delete_child(child_id: int, parent_id: int) -> bool:
    """Egyetlen GYEREK törlése. Az előfizetést NEM érinti.

    MIÉRT BIZTONSÁGOS
        Az előfizetés (csomag, csomag_lejar, csomag_tanterv, csomag_kezdet)
        a SZÜLŐ rekordján van, nem a gyerekén. Ez a függvény kizárólag a
        children tábla EGY sorát törli — a parents táblához hozzá sem nyúl.
        A gyerekhez tartozó adatok (beszélgetések, tanulási idő, pontok,
        kártyák, eredmények) az adatbázis saját CASCADE szabályai szerint
        mennek vele.

        A parent_id nem dísz: ha valaki más azonosítójával próbálkozik,
        a lekérdezés nem talál semmit, és nem törlünk semmit.
    """
    db = _session()
    try:
        child = db.scalars(
            select(Child).where(Child.id == child_id,
                                Child.parent_id == parent_id)
        ).first()
        if not child:
            return False
        db.delete(child)
        db.commit()
        return True
    except Exception:
        db.rollback()
        return False
    finally:
        db.close()


def get_topic_learning_minutes(
    child_id: int, subject: str, topic_id: str, grade: int | None = None
) -> float:
    """Visszaadja a témakörhöz tartozó összes tanulási percet.

    Ha megkapja az évfolyamot, CSAK azon az évfolyamon gyűlt perceket adja
    vissza. Enélkül az 1. és a 3. osztály azonos sorszámú leckéje ugyanaz a
    kulcs volt, és a percek átfolytak – osztályváltás után nem nullázódtak.
    """
    db = _session()
    try:
        q = select(ChildLearningTime).where(
            ChildLearningTime.child_id == child_id,
            ChildLearningTime.subject.in_(_tanulas_targy_kulcsok(subject)),
            ChildLearningTime.topic_id == topic_id,
        )
        if grade is not None:
            q = q.where(ChildLearningTime.grade == grade)
        rows = db.scalars(q).all()
        return round(sum(r.minutes for r in rows), 1)
    finally:
        db.close()


def get_topic_learning_minutes_since(
    child_id: int,
    subject: str,
    topic_id: str,
    since_dt: datetime,
    grade: int | None = None,
) -> float:
    """Visszaadja a témakörben `since_dt` utáni tanulási perceket."""
    db = _session()
    try:
        q = select(ChildLearningTime).where(
            ChildLearningTime.child_id == child_id,
            ChildLearningTime.subject.in_(_tanulas_targy_kulcsok(subject)),
            ChildLearningTime.topic_id == topic_id,
            ChildLearningTime.session_start >= since_dt,
        )
        if grade is not None:
            q = q.where(ChildLearningTime.grade == grade)
        rows = db.scalars(q).all()
        return round(sum(r.minutes for r in rows), 1)
    finally:
        db.close()


def get_incomplete_learning_sessions(child_id: int) -> list[dict[str, Any]]:
    """Megnyitott (session_end IS NULL) session-ök, időtúllépés kezeléshez."""
    db = _session()
    try:
        q = select(ChildLearningTime).where(
            ChildLearningTime.child_id == child_id,
            ChildLearningTime.session_end.is_(None),
        )
        rows = db.scalars(q).all()
        return [
            {
                "id": r.id,
                "child_id": r.child_id,
                "subject": r.subject,
                "session_start": r.session_start.isoformat(),
                "date": r.date,
            }
            for r in rows
        ]
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
    print("PostgreSQL táblák inicializálva.")


if __name__ == "__main__":
    init_db()
    print("PostgreSQL táblák inicializálva.")


# ---------------------------------------------------------------------------
# Tudáskártyák
# ---------------------------------------------------------------------------


def ensure_child_cards_table() -> None:
    """Biztosítja, hogy a child_cards tábla létezik, a beragasztva oszloppal."""
    from sqlalchemy import text

    ChildCard.__table__.create(bind=_get_engine(), checkfirst=True)
    with _get_engine().begin() as conn:
        conn.execute(text(
            "ALTER TABLE child_cards ADD COLUMN IF NOT EXISTS "
            "beragasztva BOOLEAN NOT NULL DEFAULT FALSE"))


def add_child_card(child_id: int, card_id: str) -> dict[str, Any]:
    """Kártya jóváírása.

    Visszaad: {"uj": True/False, "darab": n}
    Ha a gyereknek már megvolt a lap, csak a darabszám nő – a hívó ebből
    tudja, hogy duplikátumért érmét kell adnia.
    """
    db = _session()
    try:
        row = db.scalars(
            select(ChildCard).where(
                ChildCard.child_id == child_id,
                ChildCard.card_id == card_id,
            )
        ).first()
        if row is None:
            row = ChildCard(child_id=child_id, card_id=card_id, darab=1)
            db.add(row)
            db.commit()
            return {"uj": True, "darab": 1}
        row.darab = (row.darab or 1) + 1
        db.commit()
        return {"uj": False, "darab": row.darab}
    finally:
        db.close()


# ══ pénztárca ═══════════════════════════════════════════════════════════════
def ensure_child_wallet_table() -> None:
    """Biztosítja, hogy a child_wallet tábla létezik, a kinézet-oszlopokkal."""
    from sqlalchemy import text

    ChildWallet.__table__.create(bind=_get_engine(), checkfirst=True)
    engine = _get_engine()
    with engine.begin() as conn:
        for oszlop in (
            "kinezet VARCHAR(32) NOT NULL DEFAULT 'alap'",
            "kinezetek TEXT NOT NULL DEFAULT 'alap'",
            "regi_erme_atvezetve BOOLEAN NOT NULL DEFAULT FALSE",
            "pont_atvezetve BOOLEAN NOT NULL DEFAULT FALSE",
        ):
            conn.execute(text(
                f"ALTER TABLE child_wallet ADD COLUMN IF NOT EXISTS {oszlop}"))


def ensure_child_usage_table() -> None:
    """Biztosítja, hogy a child_usage tábla létezik."""
    ChildUsage.__table__.create(bind=_get_engine(), checkfirst=True)


def add_usage(child_id: int, *, tts_karakter: int = 0, hang_mp: float = 0.0,
              be_token: int = 0, ki_token: int = 0, keres: int = 1) -> None:
    """Fogyasztás hozzáadása a mai naphoz. Hibára NEM dob: a mérés soha ne
    akadályozza meg a gyereket a tanulásban."""
    if not child_id:
        return
    try:
        db = _session()
        try:
            ma = datetime.now(timezone.utc).date()
            row = db.scalar(select(ChildUsage).where(
                ChildUsage.child_id == child_id, ChildUsage.nap == ma))
            if row is None:
                row = ChildUsage(child_id=child_id, nap=ma)
                db.add(row)
                db.flush()
            row.tts_karakter = (row.tts_karakter or 0) + max(0, int(tts_karakter))
            row.hang_mp = (row.hang_mp or 0.0) + max(0.0, float(hang_mp))
            row.be_token = (row.be_token or 0) + max(0, int(be_token))
            row.ki_token = (row.ki_token or 0) + max(0, int(ki_token))
            row.keres = (row.keres or 0) + max(0, int(keres))
            db.commit()
        finally:
            db.close()
    except Exception:
        logger.warning("add_usage sikertelen", exc_info=True)


def mai_tts_karakter(child_id: int) -> int:
    """Mennyi felolvasást használt el a gyerek MA. A napi kerethez kell."""
    db = _session()
    try:
        ma = datetime.now(timezone.utc).date()
        row = db.scalar(select(ChildUsage).where(
            ChildUsage.child_id == child_id, ChildUsage.nap == ma))
        return int(row.tts_karakter or 0) if row else 0
    finally:
        db.close()


def get_usage(child_id: int | None = None, napok: int = 30) -> list[dict[str, Any]]:
    """Az elmúlt N nap fogyasztása. child_id nélkül minden gyerekre."""
    db = _session()
    try:
        hatar = datetime.now(timezone.utc).date() - timedelta(days=max(1, napok))
        q = select(ChildUsage).where(ChildUsage.nap >= hatar)
        if child_id:
            q = q.where(ChildUsage.child_id == child_id)
        rows = db.scalars(q.order_by(ChildUsage.nap.desc())).all()
        return [{
            "child_id": r.child_id, "nap": r.nap.isoformat(),
            "tts_karakter": r.tts_karakter or 0, "hang_mp": r.hang_mp or 0.0,
            "be_token": r.be_token or 0, "ki_token": r.ki_token or 0,
            "keres": r.keres or 0,
        } for r in rows]
    finally:
        db.close()


# ---------------------------------------------------------------------------
# ADMIN ÖSSZESÍTŐ – az üzemeltető egyetlen kérdésére válaszol:
# ki használja, mire, és mennyibe kerül.
#
# Egy hívásban gyűjti össze az összes családot, hogy ne kelljen családonként
# külön lekérdezni – tíz családnál még mindegy, százan már nem.
# ---------------------------------------------------------------------------


def admin_statisztika(napok: int = 30, ora_eltolas: int = 2) -> dict[str, Any]:
    """ÖSSZKÉP a tanulásról: mikor, mit és hogyan tanulnak.

    MIÉRT KELL: a családok listája önmagában csak felsorolás. Ebből derül
    ki, ami döntést befolyásol — hogy délután négykor van-e a csúcs, hogy
    melyik tantárgyat használják tényleg, és hogy a hangos módot kérik-e
    egyáltalán (mert az a költség java).

    Az ÓRA a session kezdetéből jön, ami UTC-ben tárolódik. Az `ora_eltolas`
    igazítja spanyol/magyar helyi időre — különben a délutáni csúcs két
    órával korábbra csúszna.
    """
    db = _session()
    try:
        ma = datetime.now(timezone.utc).date()
        hatar = ma - timedelta(days=max(1, napok))
        het_hatar = ma - timedelta(days=7)

        orak = {o: 0.0 for o in range(24)}
        hetnapok = {n: 0.0 for n in range(7)}          # 0 = hétfő
        tantargyak: dict[str, float] = {}
        modok = {"hangos": 0.0, "szoveges": 0.0, "ismeretlen": 0.0}
        aktiv_ma: set[int] = set()
        aktiv_het: set[int] = set()
        aktiv_ossz: set[int] = set()
        ossz_perc = 0.0

        for t in db.scalars(select(ChildLearningTime)
                            .where(ChildLearningTime.date >= hatar)).all():
            perc = float(t.minutes or 0.0)
            if perc <= 0:
                continue
            ossz_perc += perc
            if t.session_start is not None:
                orak[(t.session_start.hour + ora_eltolas) % 24] += perc
            if t.date is not None:
                hetnapok[t.date.weekday()] += perc
                if t.date == ma:
                    aktiv_ma.add(t.child_id)
                if t.date >= het_hatar:
                    aktiv_het.add(t.child_id)
            aktiv_ossz.add(t.child_id)
            tantargyak[t.subject or "—"] = tantargyak.get(t.subject or "—", 0.0) + perc
            kulcs = {"voice": "hangos", "text": "szoveges"}.get(
                (t.mode or "").strip(), "ismeretlen")
            modok[kulcs] += perc

        hatar_ido = datetime.combine(hatar, datetime.min.time(), timezone.utc)
        uj_szulo = db.scalar(select(func.count(Parent.id))
                             .where(Parent.created_at >= hatar_ido)) or 0
        het_ido = datetime.combine(het_hatar, datetime.min.time(), timezone.utc)
        uj_szulo_het = db.scalar(select(func.count(Parent.id))
                                 .where(Parent.created_at >= het_ido)) or 0

        return {
            "ossz_perc": round(ossz_perc, 1),
            "orak": [{"ora": o, "perc": round(orak[o], 1)} for o in range(24)],
            "ora_csucs": round(max(orak.values()) if orak else 0.0, 1),
            "hetnapok": [{"nap": n, "perc": round(hetnapok[n], 1)}
                         for n in range(7)],
            "hetnap_csucs": round(max(hetnapok.values()) if hetnapok else 0.0, 1),
            "tantargyak": sorted(
                ({"nev": k, "perc": round(v, 1)} for k, v in tantargyak.items()),
                key=lambda x: -x["perc"])[:12],
            "tantargy_csucs": round(max(tantargyak.values()) if tantargyak else 0.0, 1),
            "hangos_perc": round(modok["hangos"], 1),
            "szoveges_perc": round(modok["szoveges"], 1),
            "ismeretlen_perc": round(modok["ismeretlen"], 1),
            "aktiv_ma": len(aktiv_ma),
            "aktiv_het": len(aktiv_het),
            "aktiv_ossz": len(aktiv_ossz),
            "uj_szulo": int(uj_szulo),
            "uj_szulo_het": int(uj_szulo_het),
        }
    except Exception:                                      # pragma: no cover
        logger.exception("admin_statisztika(): nem sikerült")
        return {}
    finally:
        db.close()


def admin_csaladok(napok: int = 30) -> list[dict[str, Any]]:
    """Minden család, gyerekeivel, tanulási idejével és fogyasztásával."""
    db = _session()
    try:
        hatar_nap = datetime.now(timezone.utc).date() - timedelta(days=max(1, napok))

        gyerek_szulo: dict[int, int] = {}
        csaladok: dict[int, dict[str, Any]] = {}
        for p in db.scalars(select(Parent).order_by(Parent.created_at)).all():
            csaladok[p.id] = {
                "id": p.id, "email": p.email,
                "regisztralt": p.created_at, "utoljara": p.last_seen,
                "gyerekek": [],
            }
        for c in db.scalars(select(Child)).all():
            if c.parent_id not in csaladok:
                continue
            gyerek_szulo[c.id] = c.parent_id
            csaladok[c.parent_id]["gyerekek"].append({
                "id": c.id, "nev": c.name, "osztaly": c.grade,
                "tanterv": (c.curriculum or "HU"),
                # HOL LAKIK A CSALÁD. Eddig csak annál látszott, aki
                # rányomott a „fizetnék"-re – vagyis gyakorlatilag senkinél.
                # Pedig ez dönti el, hol érdemes hirdetni: egy Spanyolországban
                # élő, magyar tanterven tanuló gyerek MÁS, mint egy itthoni.
                "orszag": (c.country or "").upper(),
                "regio": c.region,
                "perc_hang": 0.0, "perc_szoveg": 0.0, "perc_ismeretlen": 0.0,
                "keszulek": {},
                "napi": {},
                "tantargyak": {},
                "tts_karakter": 0, "hang_mp": 0.0,
                "be_token": 0, "ki_token": 0, "keres": 0,
                "utolso_tanulas": None,
            })

        gyerek_mutato = {gy["id"]: gy
                         for cs in csaladok.values() for gy in cs["gyerekek"]}

        for t in db.scalars(select(ChildLearningTime)
                            .where(ChildLearningTime.date >= hatar_nap)).all():
            gy = gyerek_mutato.get(t.child_id)
            if gy is None:
                continue
            perc = float(t.minutes or 0.0)
            # KÉSZÜLÉK. A régi soroknál üres – azoknál nem tudjuk, és nem
            # is találjuk ki visszamenőleg. Ezért külön „?" kulcson gyűlnek,
            # hogy látszódjon, mennyi adat van még mérés előttről.
            gy["keszulek"][t.keszulek or "?"] = (
                gy["keszulek"].get(t.keszulek or "?", 0.0) + perc)
            kulcs = {"voice": "perc_hang", "text": "perc_szoveg"}.get(
                t.mode or "", "perc_ismeretlen")
            gy[kulcs] += perc
            gy["tantargyak"][t.subject] = gy["tantargyak"].get(t.subject, 0.0) + perc
            if gy["utolso_tanulas"] is None or t.date > gy["utolso_tanulas"]:
                gy["utolso_tanulas"] = t.date

        for u in db.scalars(select(ChildUsage)
                            .where(ChildUsage.nap >= hatar_nap)).all():
            gy = gyerek_mutato.get(u.child_id)
            if gy is None:
                continue
            gy["tts_karakter"] += u.tts_karakter or 0
            gy["hang_mp"] += u.hang_mp or 0.0
            gy["be_token"] += u.be_token or 0
            gy["ki_token"] += u.ki_token or 0
            gy["keres"] += u.keres or 0
            # naponkénti bontás is, hogy családonként látszódjon a lefutás
            n = gy["napi"].setdefault(u.nap, {
                "nap": u.nap, "tts_karakter": 0, "hang_mp": 0.0,
                "be_token": 0, "ki_token": 0, "keres": 0})
            n["tts_karakter"] += u.tts_karakter or 0
            n["hang_mp"] += u.hang_mp or 0.0
            n["be_token"] += u.be_token or 0
            n["ki_token"] += u.ki_token or 0
            n["keres"] += u.keres or 0

        for cs in csaladok.values():
            cs["gyerekek"].sort(key=lambda g: g["nev"] or "")
            csalad_napi: dict[Any, dict[str, Any]] = {}
            for gy in cs["gyerekek"]:
                gy["tantargyak"] = sorted(gy["tantargyak"].items(),
                                          key=lambda x: -x[1])
                gy["keszulek"] = sorted(gy["keszulek"].items(),
                                        key=lambda x: -x[1])
                for nap, n in gy["napi"].items():
                    cn = csalad_napi.setdefault(nap, {
                        "nap": nap, "tts_karakter": 0, "hang_mp": 0.0,
                        "be_token": 0, "ki_token": 0, "keres": 0})
                    for k in ("tts_karakter", "hang_mp", "be_token",
                              "ki_token", "keres"):
                        cn[k] += n[k]
                gy["napi"] = sorted(gy["napi"].values(), key=lambda x: x["nap"])
            cs["napi"] = sorted(csalad_napi.values(), key=lambda x: x["nap"])
        return sorted(csaladok.values(),
                      key=lambda c: (c["utoljara"] is None, 
                                     -(c["utoljara"].timestamp() if c["utoljara"] else 0)))
    finally:
        db.close()


def napi_fogyasztas(napok: int = 30) -> list[dict[str, Any]]:
    """Naponkénti összesítés az egész szolgáltatásra. Ebből látszik, mikor
    ugrik meg a használat – és mikor a számla."""
    db = _session()
    try:
        hatar = datetime.now(timezone.utc).date() - timedelta(days=max(1, napok))
        ossz: dict[Any, dict[str, Any]] = {}
        for u in db.scalars(select(ChildUsage).where(ChildUsage.nap >= hatar)).all():
            n = ossz.setdefault(u.nap, {
                "nap": u.nap, "tts_karakter": 0, "hang_mp": 0.0,
                "be_token": 0, "ki_token": 0, "keres": 0, "gyerek": set()})
            n["tts_karakter"] += u.tts_karakter or 0
            n["hang_mp"] += u.hang_mp or 0.0
            n["be_token"] += u.be_token or 0
            n["ki_token"] += u.ki_token or 0
            n["keres"] += u.keres or 0
            n["gyerek"].add(u.child_id)
        for n in ossz.values():
            n["gyerek"] = len(n["gyerek"])
        return sorted(ossz.values(), key=lambda x: x["nap"])
    finally:
        db.close()


def torol_meresi_adatokat(parent_id: int | None = None) -> tuple[int, int]:
    """A mérési adatok törlése. (fogyasztási sor, tanulási sor).

    A gyerekek, a haladás és a fiókok ÉRINTETLENEK: csak a statisztika ürül.
    parent_id nélkül mindenkire vonatkozik.
    """
    db = _session()
    try:
        if parent_id:
            gyerekek = [c.id for c in db.scalars(
                select(Child).where(Child.parent_id == parent_id)).all()]
        else:
            gyerekek = [c.id for c in db.scalars(select(Child)).all()]
        if not gyerekek:
            return (0, 0)
        u = db.query(ChildUsage).filter(
            ChildUsage.child_id.in_(gyerekek)).delete(synchronize_session=False)
        t = db.query(ChildLearningTime).filter(
            ChildLearningTime.child_id.in_(gyerekek)).delete(synchronize_session=False)
        db.commit()
        return (int(u or 0), int(t or 0))
    except Exception:
        db.rollback()
        logger.warning("torol_meresi_adatokat sikertelen", exc_info=True)
        return (0, 0)
    finally:
        db.close()


def szuloi_jelentes(parent_id: int, napok: int = 7) -> dict[str, Any]:
    """A szülői levél nyersanyaga: mit tanult a gyerek, mi ment jól, hol gyenge.

    Egy hívásban gyűjti össze, mert a levélküldő nem akar tízszer kérdezni.
    Ha egy gyerek nem tanult, ATTÓL IS kikerül a levélbe – a szülőnek az is
    információ, hogy a héten nem történt semmi.
    """
    ma = datetime.now(timezone.utc).date()
    hatar = ma - timedelta(days=max(1, napok))
    db = _session()
    try:
        gyerekek = []
        for c in db.scalars(select(Child).where(
                Child.parent_id == parent_id).order_by(Child.name)).all():
            percek: dict[str, float] = {}
            ossz = 0.0
            napok_halmaz = set()
            for t in db.scalars(select(ChildLearningTime).where(
                    ChildLearningTime.child_id == c.id,
                    ChildLearningTime.date >= hatar)).all():
                p = float(t.minutes or 0.0)
                if p <= 0:
                    continue
                percek[t.subject] = percek.get(t.subject, 0.0) + p
                ossz += p
                napok_halmaz.add(t.date)

            kesz, gyenge = [], []
            for sz in db.scalars(select(ChildTopicScore).where(
                    ChildTopicScore.child_id == c.id)).all():
                mikor = getattr(sz, "completed_at", None)
                if not mikor or mikor.date() < hatar:
                    continue
                tetel = {"nev": sz.topic_name or sz.topic_id,
                         "pont": int(sz.score or 0),
                         "targy": sz.subject}
                (kesz if sz.passed else gyenge).append(tetel)

            uj_szo = db.scalar(select(func.count()).select_from(Vocabulary)
                               .where(Vocabulary.child_id == c.id)) or 0
            kartya = db.scalar(select(func.count()).select_from(ChildCard)
                               .where(ChildCard.child_id == c.id)) or 0

            gyerekek.append({
                "id": c.id,
                "nev": c.name,
                "osztaly": c.grade,
                "perc": round(ossz),
                "napok": len(napok_halmaz),
                "tantargyak": sorted(percek.items(), key=lambda x: -x[1]),
                "teljesitett": kesz[:6],
                "gyenge": gyenge[:4],
                "szavak": int(uj_szo),
                "kartyak": int(kartya),
            })

        p = db.get(Parent, parent_id)
        return {
            "parent_id": parent_id,
            "email": p.email if p else "",
            "mod": (p.ertesites if p else "heti") or "heti",
            "napok": napok,
            "tol": hatar, "ig": ma,
            "gyerekek": gyerekek,
            "van_tanulas": any(g["perc"] > 0 for g in gyerekek),
        }
    finally:
        db.close()


def szuloi_reszletek(parent_id: int, napok: int = 7) -> dict[int, dict[str, Any]]:
    """A szülői lap részletei gyerekenként (2026-12-25): naponkénti percek, témakörök
    a tudástérképpel, új szavak. CSAK meglévő tanulási adat; beszélgetés-szöveg NINCS benne."""
    ma = datetime.now(timezone.utc).date()
    hatar = ma - timedelta(days=max(1, napok) - 1)
    hatar_ido = datetime.combine(hatar, datetime.min.time(), tzinfo=timezone.utc)
    db = _session()
    try:
        ki: dict[int, dict[str, Any]] = {}
        for c in db.scalars(select(Child).where(Child.parent_id == parent_id)).all():
            napi: dict[date, float] = {}
            targyak: dict[str, float] = {}
            perc: dict[tuple, float] = {}
            for t in db.scalars(select(ChildLearningTime).where(
                    ChildLearningTime.child_id == c.id, ChildLearningTime.date >= hatar)).all():
                p = float(t.minutes or 0.0)
                if p > 0:
                    napi[t.date] = napi.get(t.date, 0.0) + p
                    targyak[t.subject] = targyak.get(t.subject, 0.0) + p
                    k = (t.topic_id or "", t.grade)
                    perc[(t.subject, *k)] = perc.get((t.subject, *k), 0.0) + p
            orak = []
            idk = select(ChatMessage.session_id).where(
                ChatMessage.role == "user", ChatMessage.created_at >= hatar_ido)
            for s in db.scalars(select(ChatSession).where(
                    ChatSession.child_id == c.id, ChatSession.id.in_(idk))
                    .order_by(ChatSession.id.desc()).limit(40)).all():
                poz = s.curriculum_position if isinstance(s.curriculum_position, dict) else {}
                tk = db.scalar(select(Tudasterkep).where(Tudasterkep.session_id == s.id))
                try:
                    elemek = (json.loads(tk.adat) if tk else {}).get("e") or {}
                except Exception:
                    elemek = {}
                p = 0.0
                for targy in {s.subject, s.language or s.subject}:
                    p += perc.pop((targy, s.topic_id or "", s.grade), 0.0)
                orak.append({"targy": s.subject, "nyelv": s.language or "", "topic_id": s.topic_id,
                             "tema": poz.get("current_topic") or "", "perc": p, "elemek": elemek})
            szavak = [{"sajat": v.word_native, "idegen": v.word_foreign, "nyelv": v.language or v.subject}
                      for v in db.scalars(select(Vocabulary).where(
                          Vocabulary.child_id == c.id, Vocabulary.learned_at >= hatar_ido)
                          .order_by(Vocabulary.learned_at.desc()).limit(60)).all()]
            ki[c.id] = {"napi": napi, "orak": orak, "szavak": szavak, "targyak": sorted(targyak.items(), key=lambda x: -x[1]),
                        "perc": round(sum(napi.values())),
                        "napok": len(napi)}
        return ki
    finally:
        db.close()


def _wallet_row(db, child_id: int) -> "ChildWallet":
    row = db.get(ChildWallet, child_id)
    if row is None:
        row = ChildWallet(child_id=child_id)
        db.add(row)
        db.flush()
    # Egyszeri átvezetés: a régi, tantárgyankénti `coins` összege ide kerül,
    # hogy a gyereknek ne tűnjön el, amit korábban összegyűjtött. Minden
    # pénztárca-hozzáférésnél lefut egyszer, aztán a jelző lezárja.
    if not (row.regi_erme_atvezetve or False):
        regi = db.scalar(
            select(func.coalesce(func.sum(ChildProgress.coins), 0))
            .where(ChildProgress.child_id == child_id)
        ) or 0
        row.erme = (row.erme or 0) + int(regi)
        row.regi_erme_atvezetve = True
        db.flush()
    # A pont beolvasztása az érmébe – egyszer, gyerekenként.
    if not (row.pont_atvezetve or False):
        row.erme = (row.erme or 0) + int(row.pont or 0)
        row.pont = 0
        row.pont_atvezetve = True
        db.flush()
    return row


def get_wallet(child_id: int) -> dict[str, Any]:
    """A gyerek pénztárcája. Egy érme van az egész alkalmazásban: ez.

    Első olvasáskor egyszer átvezeti ide a régi, tantárgyankénti `coins`
    összeget, hogy a gyereknek ne tűnjön el, amit korábban összegyűjtött.
    """
    db = _session()
    try:
        r = _wallet_row(db, child_id)
        db.commit()
        return {
            # EGY valuta van. A "pont" kulcs megmaradt a régi hívók kedvéért,
            # de ugyanazt az egy egyenleget mutatja, mint az "erme".
            "pont": r.erme or 0,
            "osszes_pont": r.osszes_pont or 0,
            "erme": r.erme or 0,
            "ingyen_tasak": r.ingyen_tasak or 0,
            "tasak_szam": r.tasak_szam or 0,
            "kinezet": r.kinezet or "alap",
            "kinezetek": r.kinezetek or "alap",
            "avatar": getattr(r, "avatar", None) or "gyerek1",
            "avatarok": getattr(r, "avatarok", None) or "",
        }
    finally:
        db.close()


def spend_coins_wallet(child_id: int, mennyi: int) -> bool:
    """Érme levonása. False, ha nincs elég – ilyenkor semmit nem változtat."""
    if mennyi <= 0:
        return True
    db = _session()
    try:
        r = _wallet_row(db, child_id)
        if (r.erme or 0) < mennyi:
            db.commit()
            return False
        r.erme = (r.erme or 0) - mennyi
        db.commit()
        return True
    finally:
        db.close()


def unlock_kinezet(child_id: int, kinezet_id: str) -> str:
    """Kinézet feloldása. Visszaadja a feloldottak új listáját."""
    db = _session()
    try:
        r = _wallet_row(db, child_id)
        meglevo = [s.strip() for s in (r.kinezetek or "alap").split(",") if s.strip()]
        if kinezet_id not in meglevo:
            meglevo.append(kinezet_id)
        r.kinezetek = ",".join(meglevo)
        db.commit()
        return r.kinezetek
    finally:
        db.close()


def set_kinezet(child_id: int, kinezet_id: str) -> bool:
    """Aktív kinézet beállítása. False, ha nincs feloldva."""
    db = _session()
    try:
        r = _wallet_row(db, child_id)
        meglevo = [s.strip() for s in (r.kinezetek or "alap").split(",") if s.strip()]
        if kinezet_id not in meglevo:
            db.commit()
            return False
        r.kinezet = kinezet_id
        db.commit()
        return True
    finally:
        db.close()


def unlock_avatar(child_id: int, avatar_id: str) -> str:
    """Avatar feloldása. Visszaadja a feloldottak új listáját."""
    db = _session()
    try:
        r = _wallet_row(db, child_id)
        meglevo = [s.strip() for s in (r.avatarok or "").split(",") if s.strip()]
        if avatar_id not in meglevo:
            meglevo.append(avatar_id)
        r.avatarok = ",".join(meglevo)
        db.commit()
        return r.avatarok
    finally:
        db.close()


def set_avatar(child_id: int, avatar_id: str, *, ellenoriz: bool = True) -> bool:
    """Aktív avatar beállítása. False, ha nincs feloldva.

    Az `ellenoriz=False` a saját, kevert avatarhoz kell: azt a gyerek
    bármikor átszínezheti, ha egyszer már megvette a keverőt.
    """
    db = _session()
    try:
        r = _wallet_row(db, child_id)
        if ellenoriz:
            meglevo = [s.strip() for s in (r.avatarok or "").split(",") if s.strip()]
            if avatar_id not in meglevo:
                db.commit()
                return False
        r.avatar = avatar_id
        db.commit()
        return True
    finally:
        db.close()


def add_points(child_id: int, mennyi: int) -> dict[str, Any]:
    """Jutalom jóváírása. EGY valuta van: az érme.

    A név megmaradt, mert sok helyről hívjuk, de az összeg az érmére megy –
    a gyereknek egyetlen számot kell követnie, és mindenre költheti.
    """
    if mennyi <= 0:
        return get_wallet(child_id)
    db = _session()
    try:
        r = _wallet_row(db, child_id)
        r.erme = (r.erme or 0) + mennyi
        r.osszes_pont = (r.osszes_pont or 0) + mennyi   # életút-összeg
        db.commit()
        return {"pont": r.erme, "osszes_pont": r.osszes_pont,
                "erme": r.erme, "ingyen_tasak": r.ingyen_tasak or 0,
                "tasak_szam": r.tasak_szam or 0}
    finally:
        db.close()


def spend_points(child_id: int, mennyi: int) -> bool:
    """Levonás az érméből. False, ha nincs elég – ilyenkor nem változtat."""
    return spend_coins_wallet(child_id, mennyi)


def add_coins_wallet(child_id: int, mennyi: int) -> int:
    """Érme jóváírása duplikátumért. Visszaadja az új egyenleget."""
    db = _session()
    try:
        r = _wallet_row(db, child_id)
        r.erme = (r.erme or 0) + max(0, mennyi)
        db.commit()
        return r.erme
    finally:
        db.close()


def add_free_pack(child_id: int, mennyi: int = 1) -> int:
    db = _session()
    try:
        r = _wallet_row(db, child_id)
        r.ingyen_tasak = (r.ingyen_tasak or 0) + max(0, mennyi)
        db.commit()
        return r.ingyen_tasak
    finally:
        db.close()


def use_free_pack(child_id: int) -> bool:
    """Ingyen tasak beváltása. False, ha nincs."""
    db = _session()
    try:
        r = _wallet_row(db, child_id)
        if (r.ingyen_tasak or 0) < 1:
            db.commit()
            return False
        r.ingyen_tasak -= 1
        db.commit()
        return True
    finally:
        db.close()


def bump_pack_counter(child_id: int) -> int:
    """A kibontott tasakok száma – ebből lesz a tasak sorszáma a bontáskor."""
    db = _session()
    try:
        r = _wallet_row(db, child_id)
        r.tasak_szam = (r.tasak_szam or 0) + 1
        db.commit()
        return r.tasak_szam
    finally:
        db.close()


def get_child_cards(child_id: int) -> dict[str, dict[str, Any]]:
    """card_id -> {"darab": n, "szerezve": datetime}"""
    db = _session()
    try:
        rows = db.scalars(
            select(ChildCard).where(ChildCard.child_id == child_id)
        ).all()
        return {
            r.card_id: {"darab": r.darab or 1, "szerezve": r.szerezve,
                        "beragasztva": bool(getattr(r, "beragasztva", False))}
            for r in rows
        }
    finally:
        db.close()


def beragaszt(child_id: int, card_id: str) -> bool:
    """A gyerek beragasztotta a lapot az albumba.

    False, ha nincs is meg neki – így a böngészőből nem lehet olyan lapot
    beragasztani, amit nem szerzett meg.
    """
    db = _session()
    try:
        row = db.scalars(select(ChildCard).where(
            ChildCard.child_id == child_id,
            ChildCard.card_id == card_id,
        )).first()
        if row is None:
            return False
        row.beragasztva = True
        db.commit()
        return True
    finally:
        db.close()


def count_child_cards(child_id: int) -> int:
    """Hány KÜLÖNBÖZŐ lapja van a gyereknek."""
    db = _session()
    try:
        return len(
            db.scalars(
                select(ChildCard.card_id).where(ChildCard.child_id == child_id)
            ).all()
        )
    finally:
        db.close()


# ══ LÁTOGATOTTSÁG (2026-11-03, Sándor) ═══════════════════════════════════
# Hányan nézik meg az oldalt – SAJÁT számláló, külső szolgáltató nélkül.
# IP-címet NEM tárolunk: a "latogato" egy naponta cserélődő, visszafejthetetlen
# kód (a napi titokból + IP + böngésző). Másnapra ugyanaz az ember új kódot
# kap, így senkit nem lehet napokon át követni. Bejelentkezett szülőt és a
# „ne számolj” sütivel megjelölt gépet (Sándor gépei) nem számoljuk.
class Latogatas(Base):
    __tablename__ = "latogatasok"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nap: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    latogato: Mapped[str] = mapped_column(String(16), nullable=False)
    utvonal: Mapped[str] = mapped_column(String(120), nullable=False, server_default="/")
    eszkoz: Mapped[str] = mapped_column(String(10), nullable=False, server_default="gep")
    forras: Mapped[str] = mapped_column(String(40), nullable=False, server_default="kozvetlen")
    ido: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


# Megőrzés (2026-11-04, GDPR 5. cikk e) + AEPD: legfeljebb 13 hónap). Naponta
# egyszer (az első rögzítéskor) törli a 13 hónapnál régebbi látogatás- és
# mérés-sorokat. Hiba esetén csak naplóz, a látogatás rögzítése megy tovább.
_MEGORZES_NAP = 396
_utolso_takaritas: date | None = None


def _regi_meresek_torlese(ma: date) -> None:
    global _utolso_takaritas
    if _utolso_takaritas == ma:
        return
    _utolso_takaritas = ma
    hatar = ma - timedelta(days=_MEGORZES_NAP)
    db = _session()
    try:
        db.execute(delete(Latogatas).where(Latogatas.nap < hatar))
        db.execute(delete(Meres).where(Meres.nap < hatar))
        db.commit()
    except Exception:
        db.rollback()
        logger.warning("regi meresek torlese sikertelen", exc_info=True)
    finally:
        db.close()


def latogatas_rogzit(nap: date, latogato: str, utvonal: str, eszkoz: str, forras: str) -> None:
    _regi_meresek_torlese(nap)
    db = _session()
    try:
        db.add(Latogatas(nap=nap, latogato=latogato[:16], utvonal=(utvonal or "/")[:120],
                         eszkoz=(eszkoz or "gep")[:10], forras=(forras or "kozvetlen")[:40]))
        db.commit()
    except Exception:
        db.rollback()
        logger.warning("latogatas_rogzit sikertelen", exc_info=True)
    finally:
        db.close()


# fix285 (Sándor: „a látogatottság adja az infót – pontos, mindenre kiterjedő legyen”):
# VALÓDI LÁTOGATÓ = akinek a böngészője ténylegesen futtatta az oldalt (jelzett: idő,
# görgetés, kattintás, mintalecke-lépés, űrlap). A böngészőnek álcázott gépek (linkbejárók)
# csak letöltik az oldalt, jelezni nem jeleznek – ők a „gép” számba kerülnek.
_JS_ESEMENY = ("mlepes_", "minta_vege", "bekuldte", "regisztralt", "hiba_", "elso_ora")


def _idoszak(napok: int, veg: date | None) -> tuple[date, date]:
    veg = veg or date.today()
    return veg - timedelta(days=max(1, napok) - 1), veg


def _valodi_kulcsok(db, kezdo: date, veg: date) -> set:
    """(nap, látogatói kód) párok, akiknél a böngésző jelzett (mérés-sor van róluk)."""
    k = set(db.execute(select(Meres.nap, Meres.latogato)
                       .where(Meres.nap >= kezdo, Meres.nap <= veg)).all())
    for nap, ki, ut in db.execute(select(Latogatas.nap, Latogatas.latogato, Latogatas.utvonal)
                                  .where(Latogatas.nap >= kezdo, Latogatas.nap <= veg,
                                         Latogatas.forras == "esemeny")).all():
        if (ut or "").lstrip("#").startswith(_JS_ESEMENY):
            k.add((nap, ki))
    return k


def latogatas_osszesites(napok: int = 30, veg: date | None = None) -> list[dict[str, Any]]:
    """Naponként: egyedi látogató, oldalmegnyitás, mobilos látogató, források,
    és hány új szülői fiók jött létre aznap. A legfrissebb nap van elöl.
    fix285: „valodi” = ebből hánynál jelzett a böngésző is (a többi gép)."""
    kezdo, veg = _idoszak(napok, veg)
    db = _session()
    try:
        sorok = db.execute(
            select(Latogatas.nap, Latogatas.latogato, Latogatas.eszkoz, Latogatas.forras, Latogatas.utvonal)
            .where(Latogatas.nap >= kezdo, Latogatas.nap <= veg)
        ).all()
        regek = db.execute(
            select(Parent.created_at).where(Parent.created_at >= datetime.combine(kezdo, datetime.min.time()),
                                            Parent.created_at < datetime.combine(veg + timedelta(days=1), datetime.min.time()))
        ).all()
        valodi = _valodi_kulcsok(db, kezdo, veg)
    finally:
        db.close()
    napi: dict[date, dict[str, Any]] = {}
    for i in range(max(1, napok)):
        d = kezdo + timedelta(days=i)
        napi[d] = {"nap": d, "latogatok": set(), "megnyitas": 0, "mobil": set(), "forras": {}, "reg": 0,
                   "es": set(), "lapos": set()}
    for nap, ki, eszkoz, forras, ut in sorok:
        n = napi.get(nap)
        if n is None:
            continue
        if forras == "esemeny":                   # fix336: akiről csak esemény van (pl. egyből a mintaleckére érkezett),
            n["latogatok"].add(ki)                # az is látogató – így a felső szám és a „Hol akadnak el?” ugyanazt számolja
            if eszkoz in ("mobil", "tablet"):
                n["mobil"].add(ki)
            continue
        if (ut or "").startswith("/es"):          # fix186: spanyol oldalt nézett
            n["es"].add(ki)
        n["megnyitas"] += 1
        if ki not in n["lapos"]:
            n["forras"][forras] = n["forras"].get(forras, 0) + 1
        n["lapos"].add(ki)
        n["latogatok"].add(ki)
        if eszkoz in ("mobil", "tablet"):
            n["mobil"].add(ki)
    for (letrejott,) in regek:
        if letrejott is None:
            continue
        d = letrejott.date() if hasattr(letrejott, "date") else letrejott
        if d in napi:
            napi[d]["reg"] += 1
    ki = []
    for d in sorted(napi, reverse=True):
        n = napi[d]
        ki.append({"nap": d, "latogato": len(n["latogatok"]), "megnyitas": n["megnyitas"],
                   "mobil": len(n["mobil"]), "forras": dict(sorted(n["forras"].items(), key=lambda x: -x[1])),
                   "reg": n["reg"], "es": len(n["es"]),
                   "valodi": sum(1 for x in n["latogatok"] if (d, x) in valodi)})
    return ki


def latogatas_reszletek(napok: int = 30, veg: date | None = None, csak_valodi: bool = True) -> dict[str, Any]:
    """Részletes kép (2026-11-04): melyik oldalt nézik, honnan érkeznek, és a
    regisztrációs tölcsér – hányan jutnak el a regisztrációs oldalig, hányan
    küldik be, hol akadnak el. Egy „látogató” = egy napi kód egy adott napon."""
    kezdo, veg = _idoszak(napok, veg)
    db = _session()
    try:
        sorok = db.execute(
            select(Latogatas.nap, Latogatas.latogato, Latogatas.utvonal, Latogatas.forras, Latogatas.ido)
            .where(Latogatas.nap >= kezdo, Latogatas.nap <= veg).order_by(Latogatas.ido)
        ).all()
        valodi = _valodi_kulcsok(db, kezdo, veg)
    finally:
        db.close()
    ut: dict[tuple, dict[str, Any]] = {}
    for nap, ki, utvonal, forras, ido in sorok:
        u = ut.setdefault((nap, ki), {"oldalak": [], "forras": None, "esemeny": set()})
        if forras == "esemeny":
            u["esemeny"].add((utvonal or "").lstrip("#"))
            continue
        u["oldalak"].append(utvonal or "/")
        if u["forras"] is None and forras != "belso":
            u["forras"] = forras
    def norm(p: str) -> str:
        p = (p or "/").split("?")[0]
        if p.startswith("/es/") or p == "/es":
            p = p[3:] or "/"
        return p.rstrip("/") or "/"
    oldal_db: dict[str, set] = {}
    belepes: dict[str, int] = {}
    forras_t: dict[str, dict[str, int]] = {}
    hibak: dict[str, int] = {}
    t = {"latogato": 0, "minta_kezdte": 0, "minta_vege": 0, "csomagok": 0, "reg_oldal": 0, "bekuldte": 0, "regisztralt": 0,
         "osszes": 0, "gep": 0, "elso_ora": 0}
    # fix186: ugyanez nyelvenként (hu = magyar oldal, es = /es/ oldal)
    nyelvi = {ny: {"latogato": 0, "minta_kezdte": 0, "reg_oldal": 0, "regisztralt": 0} for ny in ("hu", "es")}
    minta_evf: dict[str, int] = {}   # fix160: melyik nyelv/évfolyam mintaleckéjét kezdték
    minta_lep: dict[str, dict[int, int]] = {}   # fix247: mintaleckénként hányan jutottak el az egyes lépésekig
    for kulcs, u in ut.items():
        oldalak = [norm(x) for x in u["oldalak"]]
        if not oldalak and not u["esemeny"]:
            continue
        t["osszes"] += 1
        if csak_valodi and kulcs not in valodi:     # fix285: a gép nem látogató
            t["gep"] += 1
            continue
        t["latogato"] += 1
        for o in set(oldalak):
            oldal_db.setdefault(o, set()).add(kulcs)
        if oldalak:
            belepes[oldalak[0]] = belepes.get(oldalak[0], 0) + 1
        latta_cs = "/csomagok" in oldalak
        latta_reg = "/register" in oldalak or "bekuldte" in u["esemeny"]
        bek = "bekuldte" in u["esemeny"]
        reg = "regisztralt" in u["esemeny"]
        t["csomagok"] += latta_cs; t["reg_oldal"] += latta_reg; t["bekuldte"] += bek; t["regisztralt"] += reg
        t["elso_ora"] += "elso_ora" in u["esemeny"]       # fix287: a regisztráció napján el is kezdte a tanulást
        # fix160: mintalecke – esemény: minta_<hu|es>_<évf>, befejezés: minta_vege
        kezdett = sorted(e for e in u["esemeny"] if e.startswith("minta_") and e != "minta_vege")
        t["minta_kezdte"] += bool(kezdett); t["minta_vege"] += "minta_vege" in u["esemeny"]
        _ny = "es" if (any((x or "").startswith("/es") for x in u["oldalak"])
                       or any(e.startswith("minta_es_") for e in u["esemeny"])) else "hu"
        _nt = nyelvi[_ny]
        _nt["latogato"] += 1; _nt["minta_kezdte"] += bool(kezdett); _nt["reg_oldal"] += latta_reg; _nt["regisztralt"] += reg
        for e in kezdett:
            minta_evf[e[6:]] = minta_evf.get(e[6:], 0) + 1
        for e in u["esemeny"]:
            if e.startswith("mlepes_"):
                try:
                    _ml, _n = e[7:].rsplit("_", 1)
                    _d = minta_lep.setdefault(_ml, {}); _d[int(_n)] = _d.get(int(_n), 0) + 1
                except Exception:
                    pass
        f = u["forras"] or "belso"
        ft = forras_t.setdefault(f, {"latogato": 0, "minta": 0, "reg_oldal": 0, "regisztralt": 0})
        ft["latogato"] += 1; ft["minta"] += bool(kezdett); ft["reg_oldal"] += latta_reg; ft["regisztralt"] += reg
        for e in u["esemeny"]:
            if e.startswith("hiba_"):
                hibak[e] = hibak.get(e, 0) + 1
    return {
        "tolcser": t,
        "oldalak": sorted(((o, len(v)) for o, v in oldal_db.items()), key=lambda x: -x[1]),
        "belepes": sorted(belepes.items(), key=lambda x: -x[1]),
        "forras": sorted(forras_t.items(), key=lambda x: -x[1]["latogato"]),
        "hibak": sorted(hibak.items(), key=lambda x: -x[1]),
        "minta_evf": sorted(minta_evf.items(), key=lambda x: -x[1]),
        # fix247: [(„hu_2”, [[lépés, hányan], …]), …] – a 99 = a végére ért
        "minta_lepesek": sorted(((k, sorted(v.items())) for k, v in minta_lep.items()),
                                key=lambda x: -max(n for _, n in x[1])),
        "nyelvi": nyelvi,
    }


# ══ KATTINTÁS ÉS GÖRGETÉS (2026-11-04, Sándor: „hova kattintanak, mit néznek
# meg?”) ═══════════════════════════════════════════════════════════════════
# Saját mérés, süti és külső cég nélkül, csak a nyilvános oldalakon. Nem az
# egér útját rögzítjük, hanem: melyik gombra/linkre kattintottak (a felirata),
# meddig görgettek le (25/50/75/100 %), és mennyi ideig voltak az oldalon.
# Beírt adatot (e-mail, jelszó) SOHA nem küld a böngésző.
class Meres(Base):
    __tablename__ = "meresek"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nap: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    latogato: Mapped[str] = mapped_column(String(16), nullable=False)
    oldal: Mapped[str] = mapped_column(String(60), nullable=False)
    fajta: Mapped[str] = mapped_column(String(10), nullable=False)   # katt | gorget | ido
    cimke: Mapped[str] = mapped_column(String(60), nullable=False, server_default="")
    ertek: Mapped[int] = mapped_column(Integer, nullable=False, server_default="0")


def meres_rogzit(nap: date, latogato: str, oldal: str, fajta: str, cimke: str, ertek: int) -> None:
    db = _session()
    try:
        db.add(Meres(nap=nap, latogato=latogato[:16], oldal=(oldal or "/")[:60], fajta=fajta[:10],
                     cimke=(cimke or "")[:60], ertek=max(0, min(int(ertek or 0), 100000))))
        db.commit()
    except Exception:
        db.rollback()
        logger.warning("meres_rogzit sikertelen", exc_info=True)
    finally:
        db.close()


def meres_osszesites(napok: int = 30, veg: date | None = None) -> list[dict[str, Any]]:
    """Oldalanként: hány látogató mérhető, mire kattintottak (egyedi látogató
    szerint), hányan jutottak le 25/50/75/100 %-ig, és a medián idő (mp)."""
    kezdo, veg = _idoszak(napok, veg)
    db = _session()
    try:
        sorok = db.execute(select(Meres.nap, Meres.latogato, Meres.oldal, Meres.fajta, Meres.cimke, Meres.ertek)
                           .where(Meres.nap >= kezdo, Meres.nap <= veg)).all()
        # 2026-11-05: honnan jött – hogy látsszon, a hirdetésből jövők
        # maradnak-e rövidebb ideig (első nem belső forrás aznap).
        lat_sorok = db.execute(select(Latogatas.nap, Latogatas.latogato, Latogatas.forras)
                               .where(Latogatas.nap >= kezdo, Latogatas.nap <= veg).order_by(Latogatas.ido)).all()
    finally:
        db.close()
    honnan: dict[tuple, str] = {}
    for nap, ki, forras in lat_sorok:
        if forras in ("esemeny", "belso"):
            continue
        honnan.setdefault((nap, ki), forras)
    o: dict[str, dict[str, Any]] = {}
    for nap, ki, oldal, fajta, cimke, ertek in sorok:
        x = o.setdefault(oldal, {"ki": set(), "katt": {}, "gorget": {}, "ido": {}})
        k = (nap, ki)
        x["ki"].add(k)
        if fajta == "katt":
            x["katt"].setdefault(cimke, set()).add(k)
        elif fajta == "gorget":
            x["gorget"][k] = max(x["gorget"].get(k, 0), ertek)
        elif fajta == "ido":
            x["ido"][k] = max(x["ido"].get(k, 0), ertek)
    ki_lista = []
    for oldal, x in o.items():
        n = len(x["ki"])
        g = list(x["gorget"].values())
        idok = sorted(x["ido"].values())
        f_ido: dict[str, list[int]] = {}
        for k, v in x["ido"].items():
            f_ido.setdefault(honnan.get(k, "belso"), []).append(v)
        forras_ido = sorted(((f, len(v), sorted(v)[len(v) // 2]) for f, v in f_ido.items()),
                            key=lambda y: -y[1])
        ki_lista.append({
            "oldal": oldal, "latogato": n,
            "katt": sorted(((c, len(v)) for c, v in x["katt"].items()), key=lambda y: -y[1])[:15],
            "gorget": {sz: sum(1 for v in g if v >= sz) for sz in (25, 50, 75, 100)},
            "gorget_n": len(g),
            "ido_median": idok[len(idok) // 2] if idok else 0,
            "forras_ido": forras_ido,
        })
    return sorted(ki_lista, key=lambda y: -y["latogato"])

