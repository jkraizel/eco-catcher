"""
🌱 Eco Catcher - Atrapa los reciclables, esquiva lo tóxico
Un juego arcade educativo sobre reciclaje y cuidado del planeta.

Controles:
    ← → : Mover canasta
    SPACE: Reiniciar (en Game Over)
    ESC: Salir
"""

import pygame
import random
import sys
import math

# ============================================================
# CONFIGURACIÓN GLOBAL
# ============================================================
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 700
FPS = 60

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN_BG = (34, 49, 34)
GREEN_LIGHT = (106, 190, 48)
GREEN_DARK = (52, 101, 36)
BROWN = (139, 90, 43)
BROWN_LIGHT = (181, 137, 84)
RED = (220, 50, 50)
RED_DARK = (160, 30, 30)
BLUE_SKY = (135, 206, 235)
YELLOW = (255, 223, 0)
ORANGE = (255, 165, 0)
GRAY = (150, 150, 150)
DARK_GRAY = (80, 80, 80)
CYAN = (0, 200, 200)
TOXIC_GREEN = (120, 255, 0)
PURPLE = (150, 50, 200)

# ============================================================
# CLASES DEL JUEGO
# ============================================================

class Particle:
    """Partículas para efectos visuales."""

    def __init__(self, x, y, color, speed_x=None, speed_y=None, lifetime=30):
        self.x = x
        self.y = y
        self.color = color
        self.speed_x = speed_x or random.uniform(-3, 3)
        self.speed_y = speed_y or random.uniform(-5, -1)
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.size = random.randint(2, 5)

    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y
        self.speed_y += 0.1  # gravedad
        self.lifetime -= 1

    def draw(self, screen):
        alpha = max(0, self.lifetime / self.max_lifetime)
        size = max(1, int(self.size * alpha))
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), size)

    def is_dead(self):
        return self.lifetime <= 0


class FallingObject:
    """Objeto que cae desde arriba."""

    # Tipos de objetos: (nombre, emoji_desc, color, puntos, es_toxico)
    TYPES = {
        "bottle": ("Botella PET", CYAN, 10, False),
        "can": ("Lata aluminio", GRAY, 15, False),
        "paper": ("Papel", WHITE, 5, False),
        "glass": ("Vidrio", BLUE_SKY, 20, False),
        "battery": ("Batería tóxica", RED, -20, True),
        "toxic": ("Residuo tóxico", TOXIC_GREEN, -30, True),
    }

    def __init__(self, level=1):
        obj_type = self._choose_type(level)
        self.name, self.color, self.points, self.is_toxic = self.TYPES[obj_type]
        self.obj_type = obj_type
        self.width = 35
        self.height = 35
        self.x = random.randint(30, SCREEN_WIDTH - 30 - self.width)
        self.y = -self.height
        base_speed = 2.0 + (level - 1) * 0.4
        self.speed = base_speed + random.uniform(-0.5, 0.5)
        self.wobble_offset = random.uniform(0, math.pi * 2)
        self.wobble_speed = random.uniform(1.5, 3.0)
        self.time = 0

    def _choose_type(self, level):
        """Elige tipo con probabilidad basada en nivel."""
        if level <= 2:
            weights = {"bottle": 30, "can": 25, "paper": 25, "glass": 10, "battery": 7, "toxic": 3}
        elif level <= 5:
            weights = {"bottle": 25, "can": 20, "paper": 20, "glass": 15, "battery": 12, "toxic": 8}
        else:
            weights = {"bottle": 20, "can": 18, "paper": 15, "glass": 17, "battery": 15, "toxic": 15}

        items = list(weights.keys())
        probs = list(weights.values())
        return random.choices(items, weights=probs, k=1)[0]

    def update(self):
        self.time += 1 / FPS
        self.y += self.speed
        self.x += math.sin(self.time * self.wobble_speed + self.wobble_offset) * 0.5

    def draw(self, screen):
        rect = pygame.Rect(self.x, self.y, self.width, self.height)

        if self.obj_type == "bottle":
            # Botella PET
            body = pygame.Rect(self.x + 8, self.y + 8, 19, 22)
            neck = pygame.Rect(self.x + 13, self.y + 2, 9, 8)
            pygame.draw.rect(screen, self.color, body, border_radius=4)
            pygame.draw.rect(screen, self.color, neck, border_radius=2)
            cap = pygame.Rect(self.x + 14, self.y, 7, 4)
            pygame.draw.rect(screen, GREEN_LIGHT, cap, border_radius=2)

        elif self.obj_type == "can":
            body = pygame.Rect(self.x + 7, self.y + 5, 21, 25)
            pygame.draw.rect(screen, self.color, body, border_radius=3)
            pygame.draw.rect(screen, DARK_GRAY, body, 2, border_radius=3)
            top = pygame.Rect(self.x + 9, self.y + 3, 17, 4)
            pygame.draw.rect(screen, DARK_GRAY, top, border_radius=2)

        elif self.obj_type == "paper":
            body = pygame.Rect(self.x + 6, self.y + 4, 23, 27)
            pygame.draw.rect(screen, self.color, body, border_radius=1)
            for i in range(3):
                y_line = self.y + 10 + i * 7
                pygame.draw.line(screen, GRAY, (self.x + 10, y_line), (self.x + 25, y_line), 1)

        elif self.obj_type == "glass":
            body = pygame.Rect(self.x + 8, self.y + 6, 19, 24)
            pygame.draw.rect(screen, self.color, body, border_radius=5)
            pygame.draw.rect(screen, WHITE, body, 2, border_radius=5)
            # Reflejo
            pygame.draw.line(screen, WHITE, (self.x + 12, self.y + 10), (self.x + 12, self.y + 22), 2)

        elif self.obj_type == "battery":
            body = pygame.Rect(self.x + 9, self.y + 6, 17, 24)
            pygame.draw.rect(screen, DARK_GRAY, body, border_radius=2)
            pygame.draw.rect(screen, RED, (self.x + 11, self.y + 10, 13, 10))
            # Terminal
            pygame.draw.rect(screen, GRAY, (self.x + 14, self.y + 2, 7, 5))
            # Símbolo peligro
            pulse = abs(math.sin(self.time * 4))
            warn_color = (255, int(50 + 200 * pulse), 0)
            pygame.draw.circle(screen, warn_color, (self.x + 17, self.y + 15), 4)

        elif self.obj_type == "toxic":
            # Barril tóxico
            body = pygame.Rect(self.x + 6, self.y + 5, 23, 25)
            pygame.draw.rect(screen, DARK_GRAY, body, border_radius=4)
            pygame.draw.rect(screen, TOXIC_GREEN, (self.x + 9, self.y + 10, 17, 12), border_radius=2)
            # Calavera simple
            pygame.draw.circle(screen, BLACK, (self.x + 17, self.y + 14), 4)
            pulse = abs(math.sin(self.time * 3))
            glow_color = (int(120 + 135 * pulse), 255, 0)
            pygame.draw.circle(screen, glow_color, (self.x + 17, self.y + 14), 3)

        return rect

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT


class Player:
    """Canasta del jugador."""

    def __init__(self):
        self.width = 70
        self.height = 50
        self.x = SCREEN_WIDTH // 2 - self.width // 2
        self.y = SCREEN_HEIGHT - 80
        self.speed = 6
        self.target_x = self.x

    def update(self, keys):
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed

        # Límites de pantalla
        self.x = max(5, min(SCREEN_WIDTH - self.width - 5, self.x))

    def draw(self, screen):
        cx = self.x + self.width // 2
        cy = self.y + self.height // 2

        # Canasta - cuerpo trapezoidal
        points_body = [
            (self.x + 10, self.y),
            (self.x + self.width - 10, self.y),
            (self.x + self.width, self.y + self.height - 5),
            (self.x, self.y + self.height - 5),
        ]
        pygame.draw.polygon(screen, BROWN, points_body)
        pygame.draw.polygon(screen, BROWN_LIGHT, points_body, 3)

        # Líneas de tejido
        for i in range(1, 4):
            y_line = self.y + i * 12
            pygame.draw.line(
                screen, BROWN_LIGHT,
                (self.x + 5, y_line),
                (self.x + self.width - 5, y_line), 1
            )
        for i in range(1, 6):
            x_line = self.x + 5 + i * 11
            pygame.draw.line(
                screen, BROWN_LIGHT,
                (x_line, self.y + 2),
                (x_line, self.y + self.height - 7), 1
            )

        # Borde superior
        pygame.draw.line(
            screen, BROWN_LIGHT,
            (self.x + 8, self.y),
            (self.x + self.width - 8, self.y), 3
        )

        # Símbolo reciclaje ♻ (simplificado)
        pygame.draw.circle(screen, GREEN_LIGHT, (cx, cy + 2), 10, 2)
        for angle in [0, 120, 240]:
            rad = math.radians(angle - 90)
            ax = cx + 8 * math.cos(rad)
            ay = cy + 2 + 8 * math.sin(rad)
            pygame.draw.circle(screen, GREEN_LIGHT, (int(ax), int(ay)), 3)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height - 10)


class EcoCatcher:
    """Clase principal del juego."""

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("🌱 Eco Catcher - Recicla y Salva el Planeta!")
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()

        # Fuentes
        self.font_big = pygame.font.Font(None, 64)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        self.font_tiny = pygame.font.Font(None, 20)

        self.reset_game()

    def reset_game(self):
        """Reinicia el estado del juego."""
        self.player = Player()
        self.objects = []
        self.particles = []
        self.score = 0
        self.lives = 3
        self.level = 1
        self.items_caught = 0
        self.items_for_next_level = 10
        self.spawn_timer = 0
        self.spawn_interval = 60  # frames entre spawns
        self.game_over = False
        self.state = "menu"  # menu, playing, game_over
        self.combo = 0
        self.max_combo = 0
        self.floating_texts = []  # (text, x, y, timer, color)
        self.bg_stars = [(random.randint(0, SCREEN_WIDTH), random.randint(0, SCREEN_HEIGHT // 3))
                         for _ in range(30)]
        self.eco_facts = [
            "Reciclar 1 lata ahorra energía para 3h de TV",
            "Una botella PET tarda 450 años en degradarse",
            "El vidrio se recicla infinitamente sin perder calidad",
            "El papel se puede reciclar hasta 7 veces",
            "Las baterías contaminan 600,000L de agua",
            "Reciclar reduce emisiones de CO2 un 30%",
            "1 tonelada de papel reciclado salva 17 árboles",
            "El aluminio reciclado usa 95% menos energía",
        ]
        self.current_fact = random.choice(self.eco_facts)
        self.fact_timer = 0

    def spawn_object(self):
        """Genera un nuevo objeto que cae."""
        self.objects.append(FallingObject(self.level))

    def spawn_particles(self, x, y, color, count=8):
        """Genera partículas en una posición."""
        for _ in range(count):
            self.particles.append(Particle(x, y, color))

    def add_floating_text(self, text, x, y, color=WHITE):
        """Agrega texto flotante que sube y desaparece."""
        self.floating_texts.append([text, x, y, 45, color])

    def check_collisions(self):
        """Verifica colisiones entre jugador y objetos."""
        player_rect = self.player.get_rect()

        for obj in self.objects[:]:
            obj_rect = obj.get_rect()

            if player_rect.colliderect(obj_rect):
                self.objects.remove(obj)

                if obj.is_toxic:
                    # ¡Atrapó algo tóxico!
                    self.lives -= 1
                    self.combo = 0
                    self.score = max(0, self.score + obj.points)
                    self.spawn_particles(obj.x + 17, obj.y + 17, RED, 12)
                    self.add_floating_text(f"{obj.points}", obj.x, obj.y, RED)
                    self.add_floating_text(f"¡{obj.name}!", obj.x - 20, obj.y - 20, RED)

                    if self.lives <= 0:
                        self.state = "game_over"
                else:
                    # ¡Reciclable atrapado!
                    self.combo += 1
                    self.max_combo = max(self.max_combo, self.combo)
                    combo_bonus = min(self.combo - 1, 5) * 5
                    total_points = obj.points + combo_bonus
                    self.score += total_points
                    self.items_caught += 1
                    self.spawn_particles(obj.x + 17, obj.y + 17, GREEN_LIGHT, 8)
                    self.add_floating_text(f"+{total_points}", obj.x, obj.y, GREEN_LIGHT)

                    if self.combo >= 3:
                        self.add_floating_text(
                            f"¡Combo x{self.combo}!", obj.x - 10, obj.y - 25, YELLOW
                        )

                    # Subir de nivel
                    if self.items_caught >= self.items_for_next_level:
                        self.level += 1
                        self.items_caught = 0
                        self.items_for_next_level = 10 + self.level * 2
                        self.spawn_interval = max(25, 60 - self.level * 4)
                        self.current_fact = random.choice(self.eco_facts)
                        self.fact_timer = 180  # 3 segundos mostrando el dato

            elif obj.is_off_screen():
                self.objects.remove(obj)
                if not obj.is_toxic:
                    # Perdió un reciclable
                    self.combo = 0

    def update(self):
        """Actualiza el estado del juego."""
        if self.state != "playing":
            return

        keys = pygame.key.get_pressed()
        self.player.update(keys)

        # Spawn de objetos
        self.spawn_timer += 1
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_object()
            self.spawn_timer = 0

        # Actualizar objetos
        for obj in self.objects:
            obj.update()

        # Actualizar partículas
        for p in self.particles[:]:
            p.update()
            if p.is_dead():
                self.particles.remove(p)

        # Actualizar textos flotantes
        for ft in self.floating_texts[:]:
            ft[2] -= 1.5  # sube
            ft[3] -= 1  # timer
            if ft[3] <= 0:
                self.floating_texts.remove(ft)

        # Fact timer
        if self.fact_timer > 0:
            self.fact_timer -= 1

        self.check_collisions()

    def draw_background(self, screen):
        """Dibuja el fondo del juego."""
        # Gradiente de cielo nocturno a verde
        for y in range(SCREEN_HEIGHT):
            ratio = y / SCREEN_HEIGHT
            r = int(15 + ratio * 20)
            g = int(20 + ratio * 35)
            b = int(40 - ratio * 25)
            pygame.draw.line(screen, (r, g, b), (0, y), (SCREEN_WIDTH, y))

        # Estrellas
        for sx, sy in self.bg_stars:
            brightness = random.randint(150, 255)
            pygame.draw.circle(screen, (brightness, brightness, brightness), (sx, sy), 1)

        # Suelo
        pygame.draw.rect(screen, GREEN_DARK, (0, SCREEN_HEIGHT - 30, SCREEN_WIDTH, 30))
        pygame.draw.line(screen, GREEN_LIGHT, (0, SCREEN_HEIGHT - 30), (SCREEN_WIDTH, SCREEN_HEIGHT - 30), 2)

        # Pasto decorativo
        for i in range(0, SCREEN_WIDTH, 15):
            h = random.randint(5, 12)
            pygame.draw.line(screen, GREEN_LIGHT, (i, SCREEN_HEIGHT - 30), (i + 3, SCREEN_HEIGHT - 30 - h), 2)

    def draw_hud(self, screen):
        """Dibuja la interfaz (HUD)."""
        # Panel superior
        hud_surface = pygame.Surface((SCREEN_WIDTH, 55), pygame.SRCALPHA)
        hud_surface.fill((0, 0, 0, 140))
        screen.blit(hud_surface, (0, 0))

        # Score
        score_text = self.font_medium.render(f"Puntos: {self.score}", True, WHITE)
        screen.blit(score_text, (15, 10))

        # Nivel
        level_text = self.font_small.render(f"Nivel {self.level}", True, YELLOW)
        screen.blit(level_text, (SCREEN_WIDTH // 2 - level_text.get_width() // 2, 5))

        # Progreso nivel
        progress = self.items_caught / self.items_for_next_level
        bar_width = 100
        bar_x = SCREEN_WIDTH // 2 - bar_width // 2
        pygame.draw.rect(screen, DARK_GRAY, (bar_x, 28, bar_width, 10), border_radius=5)
        pygame.draw.rect(screen, GREEN_LIGHT, (bar_x, 28, int(bar_width * progress), 10), border_radius=5)

        # Vidas (hojas verdes)
        for i in range(self.lives):
            x = SCREEN_WIDTH - 35 - i * 30
            y = 25
            pygame.draw.circle(screen, GREEN_LIGHT, (x, y), 10)
            pygame.draw.circle(screen, WHITE, (x, y), 10, 2)
            # Hoja interior
            pygame.draw.ellipse(screen, WHITE, (x - 3, y - 4, 6, 8))

        # Combo
        if self.combo >= 2:
            combo_color = YELLOW if self.combo < 5 else ORANGE
            combo_text = self.font_small.render(f"Combo x{self.combo}", True, combo_color)
            screen.blit(combo_text, (15, 42))

        # Eco fact (al subir de nivel)
        if self.fact_timer > 0:
            alpha = min(255, self.fact_timer * 5)
            fact_surface = self.font_tiny.render(f"💡 {self.current_fact}", True, CYAN)
            screen.blit(fact_surface, (SCREEN_WIDTH // 2 - fact_surface.get_width() // 2, 60))

    def draw_menu(self, screen):
        """Dibuja la pantalla de menú."""
        self.draw_background(screen)

        # Título
        title = self.font_big.render("ECO CATCHER", True, GREEN_LIGHT)
        title_shadow = self.font_big.render("ECO CATCHER", True, GREEN_DARK)
        screen.blit(title_shadow, (SCREEN_WIDTH // 2 - title.get_width() // 2 + 3, 153))
        screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 150))

        subtitle = self.font_medium.render("Recicla y Salva el Planeta", True, CYAN)
        screen.blit(subtitle, (SCREEN_WIDTH // 2 - subtitle.get_width() // 2, 220))

        # Instrucciones
        instructions = [
            "← → o A D : Mover canasta",
            "Atrapa reciclables: +puntos",
            "Evita lo tóxico: -vida",
            "¡Combos dan puntos extra!",
        ]
        for i, text in enumerate(instructions):
            color = WHITE if i < 2 else YELLOW
            inst = self.font_small.render(text, True, color)
            screen.blit(inst, (SCREEN_WIDTH // 2 - inst.get_width() // 2, 300 + i * 35))

        # Objetos de ejemplo
        items_info = [
            ("Botella PET +10", CYAN),
            ("Lata +15", GRAY),
            ("Papel +5", WHITE),
            ("Vidrio +20", BLUE_SKY),
            ("Batería -20 ☠", RED),
            ("Tóxico -30 ☠", TOXIC_GREEN),
        ]
        y_start = 460
        for i, (name, color) in enumerate(items_info):
            col = i % 3
            row = i // 3
            x = 80 + col * 180
            y = y_start + row * 30
            pygame.draw.circle(screen, color, (x - 10, y + 7), 6)
            item_text = self.font_tiny.render(name, True, color)
            screen.blit(item_text, (x + 2, y))

        # Botón
        pulse = abs(math.sin(pygame.time.get_ticks() / 500))
        btn_color = (int(50 + 56 * pulse), int(150 + 40 * pulse), int(30 + 18 * pulse))
        btn_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 560, 200, 50)
        pygame.draw.rect(screen, btn_color, btn_rect, border_radius=12)
        pygame.draw.rect(screen, GREEN_LIGHT, btn_rect, 3, border_radius=12)
        start = self.font_medium.render("JUGAR", True, WHITE)
        screen.blit(start, (SCREEN_WIDTH // 2 - start.get_width() // 2, 570))

        hint = self.font_tiny.render("Presiona ENTER o ESPACIO para iniciar", True, GRAY)
        screen.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2, 630))

    def draw_game_over(self, screen):
        """Dibuja la pantalla de Game Over."""
        self.draw_background(screen)

        # Overlay oscuro
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))

        # Game Over
        go_text = self.font_big.render("GAME OVER", True, RED)
        screen.blit(go_text, (SCREEN_WIDTH // 2 - go_text.get_width() // 2, 150))

        # Stats
        stats = [
            (f"Puntuación Final: {self.score}", YELLOW),
            (f"Nivel Alcanzado: {self.level}", GREEN_LIGHT),
            (f"Combo Máximo: x{self.max_combo}", ORANGE),
        ]
        for i, (text, color) in enumerate(stats):
            stat = self.font_medium.render(text, True, color)
            screen.blit(stat, (SCREEN_WIDTH // 2 - stat.get_width() // 2, 250 + i * 45))

        # Eco mensaje
        messages = [
            "Cada reciclable cuenta para un mejor planeta",
            "El futuro está en nuestras manos",
            "Pequeñas acciones generan grandes cambios",
            "La economía circular empieza contigo",
        ]
        msg = self.font_small.render(random.choice(messages), True, CYAN)
        screen.blit(msg, (SCREEN_WIDTH // 2 - msg.get_width() // 2, 420))

        # Reiniciar
        pulse = abs(math.sin(pygame.time.get_ticks() / 400))
        restart_color = (int(200 + 55 * pulse), int(200 + 55 * pulse), int(200 + 55 * pulse))
        restart = self.font_medium.render("ESPACIO para reiniciar", True, restart_color)
        screen.blit(restart, (SCREEN_WIDTH // 2 - restart.get_width() // 2, 500))

        esc = self.font_small.render("ESC para salir", True, GRAY)
        screen.blit(esc, (SCREEN_WIDTH // 2 - esc.get_width() // 2, 550))

    def draw(self):
        """Dibuja todo en pantalla."""
        screen = self.screen

        if self.state == "menu":
            self.draw_menu(screen)

        elif self.state == "playing":
            self.draw_background(screen)

            # Objetos
            for obj in self.objects:
                obj.draw(screen)

            # Jugador
            self.player.draw(screen)

            # Partículas
            for p in self.particles:
                p.draw(screen)

            # Textos flotantes
            for text, x, y, timer, color in self.floating_texts:
                alpha = min(255, timer * 8)
                ft_surface = self.font_small.render(text, True, color)
                screen.blit(ft_surface, (x, y))

            # HUD
            self.draw_hud(screen)

        elif self.state == "game_over":
            self.draw_game_over(screen)

        pygame.display.flip()

    def handle_events(self):
        """Maneja eventos de entrada."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.state == "playing":
                        self.state = "menu"
                    else:
                        return False

                if self.state == "menu":
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        self.reset_game()
                        self.state = "playing"

                elif self.state == "game_over":
                    if event.key == pygame.K_SPACE:
                        self.reset_game()
                        self.state = "playing"

        return True

    def run(self):
        """Loop principal del juego."""
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


# ============================================================
# PUNTO DE ENTRADA
# ============================================================
if __name__ == "__main__":
    game = EcoCatcher()
    game.run()
