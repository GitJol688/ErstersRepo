# ============================================================
# VARROA INVADERS
# Bienen- und Raketenanimation
# ============================================================

import pygame
from pathlib import Path

# ------------------------------------------------------------
# Pygame initialisieren
# ------------------------------------------------------------

pygame.init()

# Konstanten
W, H = 800, 600
FPS = 30

SCHWARZ = (0, 0, 0)
WEISS = (255, 255, 255)

# Fenster erstellen
fenster = pygame.display.set_mode((W, H))
pygame.display.set_caption("Varroa Invaders")

clock = pygame.time.Clock()

# Bilderverzeichnis
BILDER = Path(__file__).resolve().parent / "bilder"

# ------------------------------------------------------------
# Biene laden
# ------------------------------------------------------------

spieler = pygame.image.load(
    BILDER / "biene-sprite-sheet.png"
).convert_alpha()

# Animationsbereiche der Biene
bereich_biene = [
    pygame.Rect(i * 101, 0, 100, 100)
    for i in range(6)
]

# ------------------------------------------------------------
# Raketenbilder laden
# ------------------------------------------------------------

raketen_bilder = []

for i in range(1, 7):
    bild = pygame.image.load(
        BILDER / f"rakete_{i}.png"
    ).convert_alpha()

    # Weißen Hintergrund transparent machen
    # bild.set_colorkey((255, 255, 255))

    raketen_bilder.append(bild)

# ------------------------------------------------------------
# Raketenbilder vereinheitlichen
# ------------------------------------------------------------

# Alle Bilder auf dieselbe Größe bringen
RAKETEN_BREITE = 256
RAKETEN_HOEHE = 197

# raketen_bilder = [
 #    pygame.transform.smoothscale(
    #     bild,
     #   (RAKETEN_BREITE, RAKETEN_HOEHE)
   # )
    #for bild in raketen_bilder
# ]

# ------------------------------------------------------------
# Fester Raketenrumpf und animierter Flammenbereich
# ------------------------------------------------------------

# Bis zu dieser X-Koordinate bleibt die Rakete unverändert.
# Der Flammenschweif befindet sich rechts davon.
FLAMMEN_START = 198

# Das erste Bild dient als feste Vorlage für den Rumpf.
raketen_rumpf = raketen_bilder[0].copy()

# Alle sechs Flammen separat ausschneiden
flammen_bilder = []

for bild in raketen_bilder:

    flamme = pygame.Surface(
        (RAKETEN_BREITE - FLAMMEN_START, RAKETEN_HOEHE),
        pygame.SRCALPHA
    )

    flamme.blit(
        bild,
        (0, 0),
        pygame.Rect(
            FLAMMEN_START,
            0,
            RAKETEN_BREITE - FLAMMEN_START,
            RAKETEN_HOEHE
        )
    )

    flammen_bilder.append(flamme)

# Festen Rumpf erstellen
rumpf = pygame.Surface(
    (RAKETEN_BREITE, RAKETEN_HOEHE),
    pygame.SRCALPHA
)

rumpf.blit(
    raketen_rumpf,
    (0, 0),
    pygame.Rect(
        0,
        0,
        FLAMMEN_START,
        RAKETEN_HOEHE
    )
)

# ------------------------------------------------------------
# Animationsvariablen
# ------------------------------------------------------------

animbereich_biene = 0
animbereich_rakete = 0

zaehler_biene = 0
zaehler_rakete = 0

# Geschwindigkeit der Animation
TEMPO_BIENE = 3
TEMPO_RAKETE = 4

# ------------------------------------------------------------
# Startpositionen
# ------------------------------------------------------------

biene_x = 100
biene_y = 300

# Die Rakete bleibt fest an dieser Position
rakete_x = 500
rakete_y = 300

# Bewegungsgeschwindigkeit der Biene
geschwindigkeit = 5

spielaktiv = True

# ============================================================
# HAUPTPROGRAMMSCHLEIFE
# ============================================================

while spielaktiv:

    # --------------------------------------------------------
    # Ereignisse überprüfen
    # --------------------------------------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            spielaktiv = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                spielaktiv = False

    # --------------------------------------------------------
    # Biene bewegen
    # --------------------------------------------------------

    tasten = pygame.key.get_pressed()

    if tasten[pygame.K_UP]:
        biene_y -= geschwindigkeit
        rakete_y -= geschwindigkeit

    if tasten[pygame.K_DOWN]:
        biene_y += geschwindigkeit
        rakete_y += geschwindigkeit

    if tasten[pygame.K_LEFT]:
        biene_x -= geschwindigkeit

    if tasten[pygame.K_RIGHT]:
        biene_x += geschwindigkeit

    # Biene im Fenster halten
    biene_x = max(0, min(biene_x, W - 100))
    biene_y = max(0, min(biene_y, H - 100))

    # --------------------------------------------------------
    # Bienenanimation
    # --------------------------------------------------------

    zaehler_biene += 1

    if zaehler_biene >= TEMPO_BIENE:

        zaehler_biene = 0

        animbereich_biene = (
            animbereich_biene + 1
        ) % len(bereich_biene)

    # --------------------------------------------------------
    # Flammenanimation
    # --------------------------------------------------------

    zaehler_rakete += 1

    if zaehler_rakete >= TEMPO_RAKETE:

        zaehler_rakete = 0

        animbereich_rakete = (
            animbereich_rakete + 1
        ) % len(flammen_bilder)

    # --------------------------------------------------------
    # Spielfeld löschen
    # --------------------------------------------------------

    fenster.fill(WEISS)

    # --------------------------------------------------------
    # Biene zeichnen
    # --------------------------------------------------------

    fenster.blit(
        spieler,
        (biene_x, biene_y),
        bereich_biene[animbereich_biene]
    )

    # --------------------------------------------------------
    # Raketenrumpf zeichnen (unbeweglich)
    # --------------------------------------------------------

    fenster.blit(
        rumpf,
        (rakete_x, rakete_y)
    )

    # --------------------------------------------------------
    # Flamme zeichnen (animiert)
    # --------------------------------------------------------

    fenster.blit(
        flammen_bilder[animbereich_rakete],
        (rakete_x + FLAMMEN_START, rakete_y)
    )

    # --------------------------------------------------------
    # Fenster aktualisieren
    # --------------------------------------------------------

    pygame.display.flip()

    # Bildrate begrenzen
    clock.tick(FPS)

# ------------------------------------------------------------
# Pygame beenden
# ------------------------------------------------------------

pygame.quit()