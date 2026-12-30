---
name: "cronica-carrera"
description: "Generar cronicas de carrera con resultados del Club Atletismo Arroyo"
---

# Crónicas y Fotos — Club Atletismo Arroyo

Skill para el Club Atletismo Arroyo (Arroyo de la Encomienda, Valladolid). Úsala
siempre que el usuario pida hacer una crónica de una carrera, buscar resultados
de una prueba, editar fotos de competición con el escudo del club, o cualquier
combinación de estas tareas. Se activa ante frases como "haz la crónica de...",
"busca los resultados de...", "retoca estas fotos", "mira en runvasport", o
cuando el usuario suba PDFs de clasificaciones o fotos de carreras para editar.

Workflow completo para buscar resultados, redactar crónicas para Instagram y
editar fotos de competición con el escudo del club.

---

## 1. BUSCAR RESULTADOS

### Plataformas habituales (probar en este orden)
1. **runvasport** → `inscripciones.runvasport.es/inscripcion/<slug-carrera>/clasificaciones/`
   - Estructura del slug: normalmente `<edicion-en-romano>-<nombre-carrera>` (ej. `ix-trail-la-trabancada`)
   - Los PDFs de clasificación siguen el patrón: `.../resultados/clasificacion-general-<distancia>`
2. **buscametas** → `buscametas.com/evento/<id>/` → pestaña clasificaciones
3. **livetrail** → `<carrera>.livetrail.net/` → buscar por nombre
4. **ccnorte** → `ccnorte.com/resultados/<slug-carrera>/<modalidad>/1`
5. **sportmaniacs** → `sportmaniacs.com/es/races/<slug>/rankings`
6. **Web oficial de la carrera** → buscar enlace a clasificaciones

### Si la URL exacta no aparece en búsqueda
- Probar variantes del slug (romano/arábigo, con/sin guiones, año incluido o no)
- Buscar en Google: `site:inscripciones.runvasport.es "<nombre carrera>" 2026`
- Si sigue sin aparecer: pedir al usuario el enlace directo o que pegue los datos

### Filtrar atletas del Club Atletismo Arroyo
- Buscar "Club Atletismo Arroyo", "Atletismo Arroyo", "C.A. Arroyo" o "CA Arroyo"
- Anotar para cada atleta: posición general, posición por sexo, posición en categoría, tiempo

---

## 2. REGLA DE PREMIOS NO ACUMULABLES

**SIEMPRE preguntar al usuario:**
> "¿Los premios eran no acumulativos? Si un atleta gana la general o una categoría superior, ¿libera su puesto en la categoría?"

Si la respuesta es SÍ, aplicar la regla:
- Si un atleta gana la clasificación general → queda fuera del podio de su categoría → el siguiente finisher de esa categoría sube un puesto
- Recalcular todos los podios afectados antes de redactar la crónica

---

## 3. REDACTAR LA CRÓNICA

### Formato y tono
- Emojis **solo rojos**: 🔴 ❤️ 🏅 🥇 🥈 🥉 🏆 🙌 💪 🌟
- Tono motivador, cercano y de club
- Encabezado: `🏅 **NOMBRE CARRERA AÑO | Club Atletismo Arroyo** 🏅`
- Localización y fecha en la primera línea del cuerpo
- Cierre: `❤️ ¡[frase motivadora]!`
- Hashtags en español, siempre incluir `#CAArroyo #ClubAtletismoArroyo`

### Gancho de primera línea (regla de los 125 caracteres)
Instagram solo muestra ~125 caracteres del texto antes del "... más". Esa
primera línea es la que decide si alguien abre la crónica, así que **va antes
del encabezado** y cuenta el resultado más llamativo de la jornada.

- Máximo ~125 caracteres, incluidos emojis.
- Elegir por este orden lo que haya: victoria en la general > doblete o varios podios > podio de categoría > participación récord del club > marca personal destacada > el club presente en una carrera dura o emblemática.
- **Solo datos reales de la clasificación.** No inventar ni redondear cifras, puestos o marcas. Si no hay nada destacable, el gancho es la participación del club ("8 atletas del club en meta en la Trabancada…").
- Debe entenderse solo, sin leer el resto.
- Un emoji rojo como máximo en el gancho.

Ejemplos:
- `🥇 Victoria en la general del 21K y 3 podios de categoría para el CA Arroyo en la IX Trail La Trabancada`
- `🔴 12 atletas del club en meta y 2 podios Máster en la Media Maratón de Valladolid`

### Formato de resultados por atleta
🔴 Nombre Apellido · Pos. X general · [posición categoría] · ⏱ H:MM:SS

Si hay podio de categoría añadir el emoji correspondiente (🥇🥈🥉) antes de la posición.

### Estructura de la crónica
1. Gancho de primera línea (≤125 caracteres)
2. Encabezado
3. Contexto de la carrera (ciudad, fecha, descripción breve del recorrido/ambiente)
4. Resultados por distancia (si hay varias, separar con negrita)
5. Párrafo de cierre motivador
6. Línea de cierre con ❤️
7. Hashtags

### Ejemplo de resultado
Trail 21K:
🔴 Rubén Martín Sánchez · Pos. 1 general · 🥇 1º Sénior Masc. · ⏱ 1:23:53
🔴 Óscar Moya Viveros · Pos. 5 · 🥇 1º Máster B Masc. · ⏱ 1:33:51

### Redacción para redes
- Escribir para Instagram/Facebook: frases cortas, una idea por línea y lectura en menos de 20 segundos.
- Abrir con el gancho (≤125 caracteres) y no repetirlo en el cuerpo.
- Contexto en 2 líneas máximo: dónde, cuándo y por qué importa esa carrera. Sin relleno ni frases hechas («gran jornada», «orgullo de club» solo si aporta algo concreto).
- Nombrar a los atletas con nombre y apellidos la primera vez; después, nombre de pila.
- Resultados en líneas escaneables, agrupados por distancia o categoría con negrita. Podios primero.
- Retirados (DNF): incluirlos con «Retirado», sin dramatizar ni ocultar. Si consta el motivo, una frase breve; si no, nada.
- Si en una prueba paralela no hubo atletas del club, no mencionarla en la crónica.
- Cierre motivador de 1-2 líneas, concreto y ligado a lo ocurrido (cantera, podios, dureza), no genérico.
- Entregar la crónica lista para copiar y pegar, sin notas ni explicaciones dentro del texto. Las aclaraciones van fuera, separadas.

### Editar como persona, no como IA (dos pasadas)
**Pasada 1, fondo:** frase que valdría para cualquier carrera → cambiarla por el dato que la justifica (cifra, nombre, fecha); si no hay dato, eliminarla, nunca inventar. Fuera valoraciones que nadie ha hecho («pone de manifiesto», «refleja», «simboliza»), resúmenes finales, moralejas y previsiones optimistas. Conservar la voz del autor: frases cortas, coloquialismos, repeticiones naturales, opiniones tajantes.
**Pasada 2, forma:** eliminar importancia inflada y tono de folleto; gerundio final valorativo; «no solo X, sino también Y» y «no es X, es Y»; tríadas por costumbre; falsos rangos («desde principiantes hasta la élite»); atribuciones vagas; sinónimos forzados; avisos didácticos; vocabulario de IA (crucial, fundamental, clave, sin duda, cabe destacar, potenciar, fomentar, impulsar, robusto, integral, vibrante, testimonio de, juega un papel, un antes y un después, sinergia, ecosistema); rayas largas, comillas curvas, emojis decorativos, negritas repartidas; restos de chat («aquí tienes», «espero que te sirva»); citas o enlaces inventados. No cambiar algo solo por sobrio o culto, ni por un conector suelto como «además».
**Entrega:** solo el texto final, sin introducción ni despedida. Si pide ver los cambios, lista corta: patrón, frase original, frase nueva. En crónicas se mantiene el formato de la skill (gancho, encabezado, emojis rojos, hashtags).

---

## 4. EDITAR FOTOS CON EL ESCUDO

### Requisitos previos
El logo del club debe estar disponible. Usar **siempre** `logo_color_2019.PNG`
(el escudo del club, NO logos de patrocinadores ni de carreras).

Si no está en `/home/claude/logo_transparent.png`, generarlo así:
```python
from PIL import Image
import numpy as np

img = Image.open('/mnt/user-data/uploads/logo_color_2019.PNG').convert('RGBA')
arr = np.array(img)
# Eliminar fondo blanco
r, g, b, a = arr[:,:,0], arr[:,:,1], arr[:,:,2], arr[:,:,3]
white_mask = (r > 240) & (g > 240) & (b > 240)
arr[white_mask, 3] = 0
transparent = Image.fromarray(arr, 'RGBA')
transparent.save('/home/claude/logo_transparent.png')

# Versión blanca
white_arr = arr.copy()
mask = white_arr[:,:,3] > 10
white_arr[mask, 0] = white_arr[mask, 1] = white_arr[mask, 2] = 255
Image.fromarray(white_arr, 'RGBA').save('/home/claude/logo_white.png')
```

### Reglas de edición

**Formato:** Siempre 4:5 para Instagram (proporciones obligatorias)

**Recorte:**
- Si la foto es más ancha que 4:5 → recortar ancho centrando en el/los atletas
- Si la foto es más alta que 4:5 → recortar alto centrando en el/los atletas
- Si al recortar se cortaría a alguien importante → añadir **bandas blancas** en vez de recortar

**Mejora:**
- Contrast: 1.05–1.08
- Color/Saturación: 1.08–1.12
- Brillo: 1.03–1.08 (más en fotos oscuras o nocturnas: hasta 1.5)

**Logo:**
- Tamaño: 22–30% del ancho del canvas (más grande si el fondo lo permite)
- Posición habitual: centrado horizontalmente, a 25px del borde inferior
- Si hay texto/tiempo/dorsal importante abajo → subir el logo arriba (pos='top')
- Logo **color** sobre fondos claros o neutros
- Logo **blanco** sobre fondos oscuros, nocturnos o muy saturados
- **Nunca tapar caras, dorsales, tiempos en pantalla ni elementos clave**

**Código base de edición:**
```python
from PIL import Image, ImageEnhance

def to_4_5(img, cx=None, cy=None):
    w, h = img.size
    if w/h > 4/5:
        tw = int(h * 4/5)
        x = (w-tw)//2 if cx is None else max(0, min(cx-tw//2, w-tw))
        return img.crop((x, 0, x+tw, h))
    else:
        th = int(w * 5/4)
        y = (h-th)//2 if cy is None else max(0, min(cy-th//2, h-th))
        return img.crop((0, y, w, y+th))

def add_logo(crop, white=False, pct=0.25, pos='bottom'):
    cw, ch = crop.size
    logo_file = '/home/claude/logo_white.png' if white else '/home/claude/logo_transparent.png'
    logo = Image.open(logo_file).convert('RGBA')
    rgba = crop.convert('RGBA')
    lw = int(cw * pct)
    lh = int(lw * logo.size[1]/logo.size[0])
    lr = logo.resize((lw, lh), Image.LANCZOS)
    x = (cw-lw)//2
    y = 25 if pos=='top' else ch-lh-25
    rgba.paste(lr, (x, y), lr)
    return rgba.convert('RGB')

def enhance(img, contrast=1.06, color=1.1, bright=1.04):
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Color(img).enhance(color)
    img = ImageEnhance.Brightness(img).enhance(bright)
    return img

def add_white_bands(img):
    """Usar cuando no se puede recortar sin cortar atletas."""
    w, h = img.size
    target_h = int(w * 5/4)
    canvas = Image.new('RGB', (w, target_h), (255, 255, 255))
    canvas.paste(img, (0, (target_h - h)//2))
    return canvas
```

### Ejemplo de retoque de referencia (RRSS)
Ejemplo guardado por Rubén el 23/12/2026 en `~/workspace/club-atletismo-arroyo/sistema-diseno/ejemplos/ejemplo-retoque-rrss-venta-de-banos.jpg`. Estilo a replicar cuando pida ese retoque:
- Formato vertical 4:5. Foto a sangre completa en la parte superior, en color. El color selectivo del ejemplo no es necesario.
- Adoptar el zócalo del ejemplo: franja inferior negra separada de la foto por una línea roja fina.
- Escudo del club a la izquierda del zócalo, circular, sin deformar.
- Texto a la derecha en sans condensada, pesada y en mayúsculas: línea 1 blanca con la edición y la carrera, línea 2 roja con el lugar y la distancia, línea 3 blanca más pequeña con «CLUB ATLETISMO ARROYO • #FUERZAARROYO».
- No tapar caras ni dorsales; el atleta del club queda centrado y legible.

### Selección de fotos (si el usuario sube varias)
Priorizar en este orden:
1. Fotos en meta con arco o marcador visible
2. Fotos en podio
3. Fotos en carrera con paisaje/fondo identificable
4. Fotos grupales del equipo
5. Fotos de medallas/dorsales sobre camiseta del club

Descartar fotos muy oscuras sin posibilidad de mejora, muy borrosas o sin conexión clara con la carrera.

### Guardar y entregar
```python
out.save('/mnt/user-data/outputs/<nombre_descriptivo>.jpg', quality=93)
```
Usar `present_files` para entregar todas las fotos al usuario.

---

## 5. FLUJO COMPLETO RECOMENDADO

1. Recibir solicitud de crónica
2. Preguntar distancia/modalidad si no se sabe
3. Buscar clasificaciones (runvasport primero, luego alternativas)
4. Extraer atletas del CA Arroyo con sus datos completos
5. PREGUNTAR: "¿Los premios eran no acumulativos?"
6. Recalcular podios si aplica
7. Elegir el dato real más llamativo y escribir el gancho de primera línea (≤125 caracteres)
8. Redactar crónica con el formato establecido
9. Si hay fotos → editarlas (4:5 + logo + mejora)
10. Entregar crónica + fotos

---

## 6. ATLETAS HABITUALES (referencia)

Algunos atletas recurrentes del club:
- Rubén Martín Sánchez (Sénior Masc., trail)
- Javier Lozano Velasco (M-50, ruta y trail)
- Óscar Moya Viveros (Máster B, trail)
- José Pereda Llamas (Máster B/C, trail)
- Mario Domínguez Vega (Máster B, trail y ruta)
- Sara Fernández Villacorta (Sénior Fem., trail y ruta)
- Victoria "Vicky" De Las Heras Cantalapiedra (Máster A Fem.)
- Guillermo Mozo Pereira (Máster B, trail y ruta)
- Sergio Cimas García (Sénior Masc.)
- Adrián Domínguez Castro (Máster B)
- Rubén Pérez Vázquez (Máster C)
- Jonathan Chimeno Martín (Máster A)
- Francisco Escudero Herrero (Sénior Masc.)
- Alejandra Sanz Hnina (Sénior Fem.)
- Andrés Sánchez Martín (Máster A)
- Sara Lagüéns Pérez (Sénior Fem.)
- Mar Marcos Flores (Sénior/Máster A Fem.)
- Jorge García Carrascal (Máster A)

**Nota:** Vicky De Las Heras es femenino. Los premios no acumulativos son frecuentes en carreras locales — preguntar siempre.