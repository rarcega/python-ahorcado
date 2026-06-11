import pygame
import random
import sys
from refranes import REFRANES

# --- Configuración ---
ANCHO, ALTO = 900, 600
FPS = 60

# Colores
FONDO       = (245, 240, 230)
NEGRO       = (30,  30,  30)
ROJO        = (200, 50,  50)
VERDE       = (50,  160, 80)
AZUL        = (50,  100, 200)
GRIS        = (180, 180, 180)
GRIS_OSCURO = (100, 100, 100)
AMARILLO    = (255, 210, 50)
BLANCO      = (255, 255, 255)
NARANJA     = (230, 130, 40)

LETRAS = "abcdefghijklmnñopqrstuvwxyz"
MAX_ERRORES = 6


def normalizar(texto):
    subs = {"á":"a","é":"e","í":"i","ó":"o","ú":"u","ü":"u","ñ":"n"}
    return "".join(subs.get(c, c) for c in texto.lower())


def esta_completo(refran, letras_usadas):
    return all(c == " " or normalizar(c) in letras_usadas for c in refran)


def dibujar_horca(surface, errores, x, y):
    color = NEGRO
    grosor = 5
    # Base
    pygame.draw.line(surface, color, (x, y+220), (x+140, y+220), grosor)
    # Poste vertical
    pygame.draw.line(surface, color, (x+40, y+220), (x+40, y), grosor)
    # Poste horizontal
    pygame.draw.line(surface, color, (x+40, y), (x+120, y), grosor)
    # Cuerda
    pygame.draw.line(surface, color, (x+120, y), (x+120, y+40), grosor)

    if errores >= 1:  # cabeza
        pygame.draw.circle(surface, ROJO if errores == MAX_ERRORES else NEGRO,
                           (x+120, y+60), 20, grosor)
    if errores >= 2:  # cuerpo
        pygame.draw.line(surface, NEGRO, (x+120, y+80), (x+120, y+140), grosor)
    if errores >= 3:  # brazo izq
        pygame.draw.line(surface, NEGRO, (x+120, y+95), (x+90, y+125), grosor)
    if errores >= 4:  # brazo der
        pygame.draw.line(surface, NEGRO, (x+120, y+95), (x+150, y+125), grosor)
    if errores >= 5:  # pierna izq
        pygame.draw.line(surface, NEGRO, (x+120, y+140), (x+90, y+175), grosor)
    if errores >= 6:  # pierna der
        pygame.draw.line(surface, NEGRO, (x+120, y+140), (x+150, y+175), grosor)


def ajustar_fuente_refran(font_grande, font_media, font_pequena, refran, max_ancho):
    palabras = refran.split()
    for font in [font_grande, font_media, font_pequena]:
        lineas = []
        linea_actual = []
        for palabra in palabras:
            prueba = " ".join(linea_actual + [palabra])
            if font.size(prueba)[0] <= max_ancho:
                linea_actual.append(palabra)
            else:
                if linea_actual:
                    lineas.append(" ".join(linea_actual))
                linea_actual = [palabra]
        if linea_actual:
            lineas.append(" ".join(linea_actual))
        if len(lineas) <= 3:
            return font, lineas
    return font_pequena, lineas


class Juego:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((ANCHO, ALTO))
        pygame.display.set_caption("Ahorcado — Adivina el Refrán")
        self.clock = pygame.time.Clock()

        self.font_titulo  = pygame.font.SysFont("Arial", 32, bold=True)
        self.font_grande  = pygame.font.SysFont("Arial", 26, bold=True)
        self.font_media   = pygame.font.SysFont("Arial", 20, bold=True)
        self.font_pequena = pygame.font.SysFont("Arial", 15, bold=True)
        self.font_letra   = pygame.font.SysFont("Arial", 18, bold=True)
        self.font_info    = pygame.font.SysFont("Arial", 16)
        self.font_btn     = pygame.font.SysFont("Arial", 20, bold=True)

        self.nueva_partida()

    def nueva_partida(self):
        self.refran = random.choice(REFRANES)
        self.refran_norm = normalizar(self.refran)
        self.letras_usadas = set()
        self.errores = 0
        self.estado = "jugando"  # jugando / ganado / perdido
        self._construir_teclado()

    def _construir_teclado(self):
        self.teclas = []
        cols = 14
        inicio_x = 310
        inicio_y = 390
        tam = 38
        gap = 4
        for i, letra in enumerate(LETRAS):
            fila = i // cols
            col  = i % cols
            rect = pygame.Rect(
                inicio_x + col * (tam + gap),
                inicio_y + fila * (tam + gap + 2),
                tam, tam
            )
            self.teclas.append({"letra": letra, "rect": rect})

    def manejar_eventos(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if self.estado != "jugando":
                    if event.key == pygame.K_RETURN:
                        self.nueva_partida()
                    return
                tecla = event.unicode.lower()
                if tecla in LETRAS and tecla not in self.letras_usadas:
                    self._procesar_letra(tecla)

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.estado != "jugando":
                    if self.btn_nueva.collidepoint(event.pos):
                        self.nueva_partida()
                    return
                for t in self.teclas:
                    if t["rect"].collidepoint(event.pos):
                        letra = t["letra"]
                        if letra not in self.letras_usadas:
                            self._procesar_letra(letra)

    def _procesar_letra(self, letra):
        self.letras_usadas.add(letra)
        if letra not in self.refran_norm:
            self.errores += 1
        if esta_completo(self.refran, self.letras_usadas):
            self.estado = "ganado"
        elif self.errores >= MAX_ERRORES:
            self.estado = "perdido"

    def dibujar(self):
        self.screen.fill(FONDO)

        # Título
        titulo = self.font_titulo.render("AHORCADO — ADIVINA EL REFRÁN", True, NEGRO)
        self.screen.blit(titulo, (ANCHO // 2 - titulo.get_width() // 2, 15))

        # Horca
        dibujar_horca(self.screen, self.errores, 30, 60)

        # Contador errores
        err_txt = self.font_info.render(f"Errores: {self.errores}/{MAX_ERRORES}", True,
                                        ROJO if self.errores > 0 else GRIS_OSCURO)
        self.screen.blit(err_txt, (50, 310))

        # Refrán enmascarado
        self._dibujar_refran()

        # Teclado
        self._dibujar_teclado()

        # Overlay fin de partida
        if self.estado in ("ganado", "perdido"):
            self._dibujar_overlay()

        pygame.display.flip()

    def _dibujar_refran(self):
        palabras = self.refran.split()
        palabras_norm = self.refran_norm.split()

        # Construir líneas de guiones/letras
        lineas_display = []
        linea = []
        linea_ancho = 0
        espacio = 18
        max_ancho = 530

        for palabra, palabra_n in zip(palabras, palabras_norm):
            chars = []
            ancho_palabra = 0
            for orig, norm in zip(palabra, palabra_n):
                if norm in self.letras_usadas:
                    chars.append(orig)
                else:
                    chars.append("_")
                ancho_palabra += espacio

            if linea and linea_ancho + ancho_palabra > max_ancho:
                lineas_display.append(linea)
                linea = []
                linea_ancho = 0

            linea.append((chars, palabra_n))
            linea_ancho += ancho_palabra + espacio

        if linea:
            lineas_display.append(linea)

        y_base = 110
        for linea in lineas_display:
            x = 310
            for chars, norm in linea:
                for ch, n in zip(chars, norm):
                    color = AZUL if ch != "_" else GRIS_OSCURO
                    txt = self.font_grande.render(ch, True, color)
                    self.screen.blit(txt, (x, y_base))
                    # guión bajo
                    pygame.draw.line(self.screen, NEGRO, (x, y_base + 30), (x + 14, y_base + 30), 2)
                    x += espacio
                x += espacio  # espacio entre palabras
            y_base += 50

    def _dibujar_teclado(self):
        for t in self.teclas:
            letra = t["letra"]
            usada = letra in self.letras_usadas
            en_refran = letra in self.refran_norm

            if usada and en_refran:
                color_fondo = VERDE
                color_texto = BLANCO
            elif usada and not en_refran:
                color_fondo = GRIS
                color_texto = BLANCO
            else:
                color_fondo = AZUL
                color_texto = BLANCO

            pygame.draw.rect(self.screen, color_fondo, t["rect"], border_radius=6)
            txt = self.font_letra.render(letra, True, color_texto)
            self.screen.blit(txt, (
                t["rect"].centerx - txt.get_width() // 2,
                t["rect"].centery - txt.get_height() // 2
            ))

    def _dibujar_overlay(self):
        overlay = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        self.screen.blit(overlay, (0, 0))

        if self.estado == "ganado":
            msg = "¡ENHORABUENA!"
            color_msg = AMARILLO
            sub = f'"{self.refran}"'
        else:
            msg = "¡HAS PERDIDO!"
            color_msg = ROJO
            sub = f'El refrán era: "{self.refran}"'

        txt_msg = self.font_titulo.render(msg, True, color_msg)
        self.screen.blit(txt_msg, (ANCHO // 2 - txt_msg.get_width() // 2, 200))

        # Refrán en varias líneas si es largo
        _, lineas = ajustar_fuente_refran(
            self.font_media, self.font_media, self.font_info, sub, 700)
        for i, linea in enumerate(lineas):
            t = self.font_media.render(linea, True, BLANCO)
            self.screen.blit(t, (ANCHO // 2 - t.get_width() // 2, 260 + i * 30))

        # Botón nueva partida
        self.btn_nueva = pygame.Rect(ANCHO // 2 - 110, 360, 220, 50)
        pygame.draw.rect(self.screen, VERDE, self.btn_nueva, border_radius=10)
        btn_txt = self.font_btn.render("Jugar de nuevo  [Enter]", True, BLANCO)
        self.screen.blit(btn_txt, (
            self.btn_nueva.centerx - btn_txt.get_width() // 2,
            self.btn_nueva.centery - btn_txt.get_height() // 2
        ))

    def run(self):
        self.btn_nueva = pygame.Rect(0, 0, 0, 0)
        while True:
            self.manejar_eventos()
            self.dibujar()
            self.clock.tick(FPS)


if __name__ == "__main__":
    Juego().run()
