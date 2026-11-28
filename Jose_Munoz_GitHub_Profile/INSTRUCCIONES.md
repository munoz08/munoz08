# Archivos del perfil de GitHub

1. Crea o abre el repositorio llamado exactamente `munoz08` (el mismo nombre de tu usuario).
2. Sube todo el contenido de esta carpeta conservando su estructura.
3. Copia tu archivo actual `logo-cuc.png` en la raíz del repositorio. El README mantiene la referencia `./logo-cuc.png`; no lo elimines ni cambies su nombre.
4. Asegúrate de que la rama principal se llame `main`.
5. Abre **Actions**, habilita los workflows si GitHub lo solicita y ejecuta **Actualizar estadísticas de GitHub** con **Run workflow**.

## Estadísticas propias

`scripts/generate_stats.py` consulta la API de GitHub y crea dos tarjetas SVG:
- `assets/stats/overview.svg`: repositorios, estrellas, forks y lenguajes detectados.
- `assets/stats/languages.svg`: distribución de lenguajes según el tamaño de código.

GitHub Actions las actualiza automáticamente cada lunes y también permite ejecutarlas manualmente. El workflow utiliza `GITHUB_TOKEN`; no necesitas crear un token personal.

## Enlace de MartGo

Como no se proporcionó la URL exacta del repositorio MartGo, el enlace de la tabla lleva temporalmente a los repositorios del perfil `munoz08`. Cuando tengas el enlace directo, reemplaza esa URL en la fila de MartGo del README.
