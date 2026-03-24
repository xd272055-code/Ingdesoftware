# Mini Sephora - Aplicación Angular (Frontend)

Este directorio está preparado para alojar el frontend en Angular de tu entorno "Mini Sephora".
Como detectamos que actualmente no tienes Node.js ni npm instalados, hemos generado las dependencias básicas (`package.json`).

## Cómo ejecutar la aplicación Angular real en el futuro:

1. Instala **Node.js** desde la página oficial: https://nodejs.org/
2. Abre la terminal en esta carpeta (`c:\ingsosftware\Ingdesoftware\frontend\`).
3. Ejecuta el siguiente comando para generar la estructura completa de Angular si deseas iniciar desde cero:
   ```bash
   npx @angular/cli new mini-sephora-app --directory ./
   ```
4. O, si simplemente quieres instalar las dependencias actuales, ejecuta:
   ```bash
   npm install
   ```
5. Luego, arranca el servidor Angular con:
   ```bash
   npm start
   ```

## Alternativa Inmediata (Sin instalar nada):

En la carpeta principal del proyecto (`c:\ingsosftware\Ingdesoftware\`) hemos creado el archivo **`mini_sephora_demo.html`**. 
Ese archivo **puedes abrirlo ahora mismo** en cualquier navegador web haciendo doble clic. Está diseñado con la misma estructura visual "Premium" de Sephora usando HTML/CSS/JS nativo, y conecta con tu base de datos Python si el servidor `app.py` está corriendo.
