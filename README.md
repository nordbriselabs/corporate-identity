# nordbriselabs – Corporate Identity

Logos, Farben und Schriften für **nordbriselabs**.

Design-Canvas mit allen Entwürfen und Marketing-Materialien:
https://claude.ai/artifact/YKw2TyHfXoaJnaXJ3pjRQt

## Logo

**Bildmarke „Prompt-Welle“ `›~`**: Terminal-Prompt (›) + Welle (~). `~` ist zugleich das Unix-Home-Verzeichnis.

**Wortmarke**: `nordbrise` in Space Grotesk SemiBold, `labs` in JetBrains Mono Medium in der Akzentfarbe. Immer kleingeschrieben.

| Datei | Verwendung |
|---|---|
| `logo/lockup-color.svg` | Primärlogo auf hellem Grund |
| `logo/lockup-negative.svg` | Primärlogo auf Tiefsee |
| `logo/mark-color.svg` | Bildmarke farbig |
| `logo/mark-negative.svg` | Bildmarke auf dunklem Grund |
| `logo/mark-black.svg` / `logo/mark-white.svg` | Einfarbig |
| `logo/app-icon.svg` | App-Icon, Favicon, Profilbild |

> Die Wortmarke in den Lockup-SVGs nutzt echte Schrift (`<text>`). Für Druck oder Systeme ohne die Webfonts: Schriften installieren oder die Texte in Pfade umwandeln (z. B. Inkscape: *Pfad › Objekt in Pfad umwandeln*).

**Schutzraum**: rund um das Logo mindestens die halbe Höhe der Bildmarke frei lassen.
**Mindestgröße**: Bildmarke 16 px, Lockup 120 px breit.

## Farben

| Name | Hex | Einsatz |
|---|---|---|
| Tiefsee | `#0E2A47` | Hauptfarbe, dunkle Flächen, Text |
| Brise | `#138A86` | Akzent auf hellem Grund |
| Gischt | `#5FD3C9` | Akzent auf dunklem Grund |
| Schaum | `#E8F4F3` | heller Grund, Schrift auf Tiefsee |
| Nebel | `#F3F6F8` | neutraler heller Grund |
| Grau | `#4A5D6B` | Nebentext auf hellem Grund |
| Grau dunkel | `#9FB6C8` | Nebentext auf Tiefsee |

Als Tokens: `tokens/tokens.json` und `tokens/colors.css` (CSS-Variablen `--nbl-*`).

## Schrift

- **Space Grotesk** (Google Fonts, OFL): Wortmarke, Überschriften, Fließtext
- **JetBrains Mono** (Google Fonts, OFL): „labs“, Labels, Terminal-Zeilen

## Stil

- Wellenlinien-Muster als dezenter Hintergrund
- Terminal-Optik: Prompt `›`, Tilde `~`, Mono-Schrift
- Flache Farbflächen, keine Verläufe, keine Emojis

Slogan (Vorschlag): **„Software mit Rückenwind.“**

## Produktmarken

Produkte folgen dem Aufbau der Dachmarke: Bildmarke aus runden Strichen (Raster 120 × 120, Strichstärke 13) in Tiefsee plus einem Akzent in Brise bzw. Gischt, Wortmarke kleingeschrieben in Space Grotesk SemiBold. Gleiche Dateien je Marke wie oben (`lockup-*`, `mark-*`, `app-icon`). Die Wortmarken sind bereits in Pfade umgewandelt, es müssen keine Schriften installiert sein.

### Heimro – `brands/heimro/`

**Bildmarke „Dach über Welle“ `^~`**: Dach (Heim) über der Welle; die Tilde `~` ist wie bei `›~` das Home-Verzeichnis.

### open-clubmanager – `brands/open-clubmanager/`

**Bildmarke „Offener Kreis“**: Der Verein als Kreis mit einer Lücke, durch die ein neues Mitglied (Punkt) hinzukommt. Wortmarke: `open-` in JetBrains Mono Medium in der Akzentfarbe, `clubmanager` in Space Grotesk SemiBold.

PNG-Vorschauen und Übersicht: `brands/previews/` (`overview.png`). Neu erzeugen: `python3 brands/generate.py brands <Pfad zu SpaceGrotesk-SemiBold.ttf>`.
