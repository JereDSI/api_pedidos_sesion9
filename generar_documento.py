from docx import Document

doc = Document()

doc.add_heading('API de Pedidos - Documentación del Proyecto (Sesión 11)', 0)

doc.add_heading('1. Problema', level=1)
doc.add_paragraph('Se necesita una API de pedidos que permita registrar, consultar y actualizar el estado de los pedidos de forma persistente, con validación de datos y manejo de errores HTTP.')

doc.add_heading('2. Objetivo', level=1)
doc.add_paragraph('Desarrollar un MVP funcional de una API de pedidos con Node.js y Express, integrando las funcionalidades prioritarias y documentándolas para su entrega.')

doc.add_heading('3. Diagnóstico del proyecto actual', level=1)
doc.add_paragraph('Proyecto: API_Pedidos_Sesion9 (Node.js + Express).')
doc.add_paragraph('Funciona: registro, consulta, actualización y eliminación de pedidos con persistencia en data/pedidos.json.')
doc.add_paragraph('Mejoras aplicadas: validación de datos, manejo de errores HTTP (200, 201, 400, 404, 500), endpoint de pedidos activos (HU-04), persistencia segura y documentación.')

doc.add_heading('4. Lo que pide el PDF (Sesión 11)', level=1)
items = [
 'MVP funcional con 2 a 4 funcionalidades prioritarias.',
 'Integración: flujo principal funcionando de extremo a extremo.',
 'Git: commits descriptivos y reales.',
 'GitHub: código actualizado en el repositorio.',
 'Registro de avances: responsables y estados.',
 'Registro de incidencias: problemas y correcciones.',
 'Demostración: proyecto ejecutándose correctamente.',
 'Priorización MUST, SHOULD y COULD.',
 'Secuencia de trabajo con Git y commits que expliquen el avance.',
 'Distribución del trabajo y responsables.',
 'Producto esperado para la evaluación.',
]
for i in items:
    doc.add_paragraph(i, style='List Bullet')

doc.add_heading('5. Funcionalidades del MVP', level=1)
hu = [
 'HU-01: Registrar pedidos.',
 'HU-02: Consultar pedidos.',
 'HU-03: Actualizar el estado de los pedidos.',
 'HU-04: Visualizar los pedidos activos.',
]
for h in hu:
    doc.add_paragraph(h, style='List Bullet')

doc.add_heading('6. Requisitos técnicos', level=1)
reqs = [
 'Node.js y Express.',
 'API REST funcional con GET, POST, PATCH y DELETE.',
 'Validación de datos recibidos.',
 'Generación de identificadores para los pedidos.',
 'Persistencia de datos (archivo JSON).',
 'Manejo de errores HTTP 200, 201, 400, 404 y 500.',
 'Mensajes claros para el usuario.',
 'Evitar pedidos con información vacía o cantidades inválidas.',
 'Estructura de carpetas ordenada.',
]
for r in reqs:
    doc.add_paragraph(r, style='List Bullet')

doc.add_heading('7. GitHub (básico)', level=1)
gh = [
 'Crear una cuenta en https://github.com.',
 'Crear un repositorio nuevo (New).',
 'Subir archivos con Add file → Upload files o GitHub Desktop.',
 'Hacer commits con mensajes descriptivos.',
 'Ver commits en la pestaña Commits.',
 'No subir archivos .env, contraseñas ni node_modules.',
]
for g in gh:
    doc.add_paragraph(g, style='List Bullet')

doc.add_heading('8. Git y commits', level=1)
doc.add_paragraph('Cada integrante debe tener su propio proyecto y su propio historial de commits. No inventar autores, fechas ni commits. Personalizar el README y documentar la contribución individual.')
doc.add_paragraph('Commits recomendados:')
commits = [
 'Inicializa proyecto API de pedidos',
 'Implementa validación de pedidos',
 'Mejora registro de pedidos',
 'Integra consulta por identificador',
 'Integra actualización de estados',
 'Corrige errores de pedidos no encontrados',
 'Agrega validación de cantidades',
 'Documenta endpoints en README',
 'Registra incidencias y soluciones',
 'Verifica funcionalidades del MVP',
]
for c in commits:
    doc.add_paragraph(c, style='List Bullet')

doc.add_heading('9. Documentación obligatoria', level=1)
docs = ['README.md', 'REGISTRO_AVANCES.md', 'INCIDENCIAS.md', 'PRODUCT_BACKLOG.md']
for d in docs:
    doc.add_paragraph(d, style='List Bullet')

doc.add_heading('10. Pruebas (Postman)', level=1)
tests = [
 'Registrar un pedido correctamente.',
 'Rechazar un pedido con campos vacíos.',
 'Consultar todos los pedidos.',
 'Buscar un pedido por ID.',
 'Mostrar mensaje cuando no existe.',
 'Actualizar el estado.',
 'Manejar cantidades inválidas.',
 'Comprobar que los datos continúan guardados después de reiniciar el servidor.',
]
for t in tests:
    doc.add_paragraph(t, style='List Bullet')

doc.add_heading('11. Checklist de entrega', level=1)
check = [
 'El proyecto ejecuta sin errores.',
 'El registro de pedidos funciona.',
 'La consulta de pedidos funciona.',
 'La actualización de estados funciona.',
 'Los datos permanecen guardados.',
 'Las pruebas de Postman están verificadas.',
 'Existe un README actualizado.',
 'Existe un registro de avances.',
 'Existe un registro de incidencias.',
 'Los commits muestran el trabajo realizado.',
 'El repositorio está actualizado en GitHub.',
 'Cada integrante tiene su propio repositorio.',
]
for c in check:
    doc.add_paragraph('[ ] ' + c)

doc.add_heading('12. Conclusión', level=1)
doc.add_paragraph('El proyecto API de Pedidos se desarrolló como un Producto Mínimo Viable (MVP) funcional, cumpliendo con las historias de usuario prioritarias. La API REST construida con Node.js y Express permite validar datos, manejar errores HTTP y persistir la información, garantizando que los datos se mantengan incluso después de reiniciar el servidor. El uso de Git y GitHub permitió registrar el avance de forma ordenada y transparente, y la documentación generada asegura que el MVP sea demostrable y esté listo para su entrega y evaluación.')

doc.save('C:/api_pedidos_sesion9/Documentacion_Proyecto.docx')
print('Generado Documentacion_Proyecto.docx')
