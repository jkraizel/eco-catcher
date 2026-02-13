# 🌱 Eco Catcher

**Atrapa los reciclables, esquiva lo tóxico. ¡Recicla y salva el planeta!**

Un juego arcade educativo sobre reciclaje y cuidado del medio ambiente, desarrollado con Python y Pygame.

## 🎮 Cómo Jugar

- **← → o A/D**: Mover la canasta
- **Atrapa** objetos reciclables (botellas, latas, papel, vidrio) para ganar puntos
- **Esquiva** residuos tóxicos y baterías que te quitan vidas
- **Combos**: Atrapa consecutivamente para multiplicar puntos
- Sube de nivel cada 10+ objetos reciclados

### Puntuación
| Objeto | Puntos | Tipo |
|--------|--------|------|
| Botella PET | +10 | ♻️ Reciclable |
| Lata Aluminio | +15 | ♻️ Reciclable |
| Papel | +5 | ♻️ Reciclable |
| Vidrio | +20 | ♻️ Reciclable |
| Batería | -20 | ☠ Tóxico |
| Residuo Tóxico | -30 | ☠ Tóxico |

## 🚀 Instalación

```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/eco-catcher.git
cd eco-catcher

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar el juego
python eco_catcher.py
```

## 📦 Requisitos

- Python 3.8+
- Pygame 2.0+

## 🗂 Estructura del Proyecto

```
eco-catcher/
├── eco_catcher.py      # Juego principal
├── requirements.txt    # Dependencias
└── README.md           # Este archivo
```

## 🌍 Misión

Este juego forma parte de una serie de juegos educativos enfocados en:
- Energías renovables
- Economía circular
- Tecnologías del futuro
- Pensamiento estratégico

## 📋 Historial de Commits (guía de desarrollo)

```
feat: init project + game window
feat: add player movement
feat: add falling objects with types
feat: add collision detection + score
feat: add combo system
feat: add levels + difficulty scaling
feat: add particles + visual effects
feat: add menu + game over screens
feat: add eco facts on level up
docs: add README
```

## 📄 Licencia

MIT License
