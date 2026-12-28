# Bienen-Animation


# Importieren und Initialisieren der Pygame-Bibliothek
import pygame
from pygame.locals import *

pygame.init()

# Variablen/Konstanten setzen
W, H = 800, 600
FPS = 30

SCHWARZ = (0, 0, 0)
WEISS = (255, 255, 255)

spielaktiv = True

# Spielerbild laden
spieler = pygame.image.load("bilder/biene-sprite-sheet.png")

# Animationsbereiche festlegen
bereich = [
    (0, 0, 100, 100),
    (101, 0, 100, 100),
    (202, 0, 100, 100),
    (303, 0, 100, 100),
    (404, 0, 100, 100),
    (505, 0, 100, 100)
]

animbereich = 0

# Fenster erstellen
fenster = pygame.display.set_mode((W, H))
pygame.display.set_caption("Varroa Invaders")

clock = pygame.time.Clock()

# Startposition der Biene
biene_x = 100
biene_y = 300

# Bewegungsgeschwindigkeit
geschwindigkeit = 5


# Hauptprogrammschleife ------------------------------------------------------------------------------------------------
while spielaktiv:

    # Ereignisse überprüfen
    for event in pygame.event.get():

        # Beenden bei ESC oder Fenster schließen
        if event.type == QUIT or (
            event.type == KEYDOWN and event.key == K_ESCAPE
        ):
            spielaktiv = False

    # Spiellogik

    # Aktuell gedrückte Tasten ermitteln
    tasten = pygame.key.get_pressed()

    # Biene nach oben bewegen
    if tasten[pygame.K_UP]:
        biene_y -= geschwindigkeit

    # Biene nach rechts bewegen
    if tasten[pygame.K_RIGHT]:
        biene_x += geschwindigkeit

    # Biene nach unten bewegen
    if tasten[pygame.K_DOWN]:
        biene_y += geschwindigkeit

    # Biene nach links bewegen
    if tasten[pygame.K_LEFT]:
        biene_x -= geschwindigkeit

    # Biene innerhalb des Fensters halten
    biene_x = max(0, min(biene_x, W - 100))
    biene_y = max(0, min(biene_y, H - 100))

    # Spielfeld löschen
    fenster.fill(WEISS)

    # Animationsbereich erhöhen
    animbereich += 1

    if animbereich > 5:
        animbereich = 0

    # Spieler zeichnen
    fenster.blit(spieler, (biene_x, biene_y), bereich[animbereich])

    # Fenster aktualisieren
    pygame.display.flip()

    # Bildrate begrenzen
    clock.tick(FPS)

# Pygame sauber beenden
pygame.quit()