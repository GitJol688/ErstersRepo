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

# Fenster erstellen
fenster = pygame.display.set_mode((W, H))
pygame.display.set_caption("Varroa Invaders")

clock = pygame.time.Clock()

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


raketen_bilder=[]
for i in range(1, 7):
    # print (f"bilder/rakete_{i}.png")
    bild = rakete = pygame.image.load(f"bilder/rakete_{i}.png").convert_alpha()
    # Schwarzen Hintergrund transparent machen
    bild.set_colorkey(SCHWARZ)
    raketen_bilder.append(bild)


bereich_rakete =[(i * 256, 0, 256, 197) for i in range(6)]

animbereich = 0
animbereich_rakete = 0
animationzaehler = 0






# Startposition der Biene
biene_x = 100
biene_y = 300

# Startposition der Rakete
rakete_x = 500
rakete_y = 300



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
    # Rakete zeichnen
    fenster.blit(rakete, (rakete_x, rakete_y), bereich_rakete[animbereich])
    # Fenster aktualisieren
    pygame.display.flip()
    # print("Rakete:",rakete.get_size())

    # Bildrate begrenzen
    clock.tick(FPS)

# Pygame sauber beenden
pygame.quit()