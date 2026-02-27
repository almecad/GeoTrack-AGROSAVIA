# GeoTrack AGROSAVIA - Guía de Uso

Esta es una aplicación prototipo diseñada para funcionar directamente en el navegador del celular (Chrome/Edge) y permite el seguimiento GPS preciso para exportación a SIG.

## Cómo probarla ahora:
1.  Abre el archivo `index.html` en tu computadora para ver el diseño.
2.  **En el celular:** Para que el GPS funcione correctamente, la app debe servirse a través de un servidor (no funciona abriendo el archivo localmente por seguridad de Android/iOS). Puedes usar:
    *   **Live Server** (Extensión de VS Code).
    *   Subir estos archivos a un repositorio de GitHub y activar **GitHub Pages**.
    *   Al abrirla en el móvil, verás la opción de "Añadir a la pantalla de inicio" (Instalar).

## Funcionalidades incluidas:
*   **Seguimiento en vivo:** Dibuja la línea verde mientras caminas.
*   **Puntos de Interés (POI):** Guarda la ubicación exacta con comentarios.
*   **Exportación GeoJSON:** El archivo generado se puede arrastrar directamente a **QGis** o **ArcGis Pro**.
*   **Alta Precisión:** Configurada para forzar el uso del sensor GPS del hardware (`enableHighAccuracy: true`).

## Próximos pasos (Hacia la Play Store):
Para convertir esto en una aplicación de la Play Store:
1.  **Capacitor.js:** Podemos usar este framework para "envolver" este código web y convertirlo en un proyecto nativo de Android Studio sin cambiar el código.
2.  **Mapas Offline:** Para que el mapa se vea sin internet, necesitamos descargar "tiles" (cuadros del mapa) a la memoria del teléfono.
3.  **Base de Datos Nativa:** Migrar de la memoria del navegador a una base de datos SQLite para evitar pérdida de datos si el navegador se cierra.

---
> [!TIP]
> **Calibración:** Antes de iniciar un recorrido importante, camina unos 10 metros para que el GPS de tu celular se estabilice y la precisión baje de 20m a 3-5m.
