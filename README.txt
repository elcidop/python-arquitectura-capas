<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <title>Python Main - Proyecto Educativo</title>
  <style>
    body { font-family: Arial, sans-serif; line-height: 1.6; padding: 20px; background: #f7f8fb; color: #1f2937; }
    h1, h2, h3 { color: #111827; }
    h1 { border-bottom: 4px solid #2563eb; padding-bottom: 10px; }
    h2 { margin-top: 32px; color: #1d4ed8; }
    h3 { color: #1e3a8a; }
    p { margin: 12px 0; }
    ul { margin: 10px 0 10px 24px; }
    li { margin: 6px 0; }
    .box { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 20px; margin-bottom: 24px; }
    .tag { display: inline-block; background: #e0f2fe; color: #0369a1; padding: 4px 10px; border-radius: 999px; margin-right: 8px; font-size: 0.95em; }
    code { background: #f3f4f6; padding: 4px 8px; border-radius: 6px; }
    pre { background: #1e293b; color: #f8fafc; padding: 16px; border-radius: 12px; overflow-x: auto; }
    a { color: #2563eb; text-decoration: none; }
  </style>
</head>
<body>
  <h1>Python Main - Proyecto Educativo</h1>
  <p>Este proyecto ha sido actualizado para funcionar con <strong>una Arquitectura por Capas</strong>. Actualmente está organizado para que sea más mantenible, claro y fácil de escalar.</p>

  <div class="box">
    <h2>✳️ Actualización principal</h2>
    <p>Se reorganizó la aplicación dentro de las capas de <strong>Models</strong>, <strong>Services</strong> y <strong>Repositories</strong>. El archivo <code>src/app.py</code> ahora orquesta el flujo entre estas capas sin contener la lógica de negocio principal.</p>
    <h3>Carpetas actualizadas</h3>
    <ul>
      <li><code>src/models/</code>: modelos de dominio con <code>User</code> y <code>DataEntry</code>.</li>
      <li><code>src/services/</code>: lógica de negocio para análisis, procesamiento y gestión de usuarios.</li>
      <li><code>src/repositories/</code>: almacenamiento en memoria abstraído y CRUD para datos y usuarios.</li>
      <li><code>src/app.py</code>: punto de orquestación simplificado.</li>
      <li><code>src/__init__.py</code>: exporta componentes públicos y define versión <code>2.0.0</code>.</li>
      <li><code>docs/ARCHITECTURE.txt</code>: nueva documentación explicativa de la arquitectura.</li>
    </ul>
  </div>

  <div class="box">
    <h2>📁 Estructura de Carpetas</h2>
    <pre>python-main/
├── src/
│   ├── models/
│   │   ├── user.py
│   │   └── data_entry.py
│   ├── services/
│   │   ├── text_analyzer.py
│   │   ├── data_processor.py
│   │   └── user_service.py
│   ├── repositories/
│   │   ├── data_repository.py
│   │   └── user_repository.py
│   ├── app.py
│   ├── config.py
│   └── __init__.py
├── utils/
├── tests/
├── docs/
├── data/
├── main.py
├── config.ini
├── requirements.txt
└── setup.py</pre>
  </div>

  <div class="box">
    <h2>🧩 Arquitectura por Capas</h2>
    <p>La aplicación está organizada en capas separadas para que cada responsabilidad quede clara:</p>
    <ul>
      <li><strong>Models</strong>: estructuras de datos y validación.</li>
      <li><strong>Services</strong>: reglas de negocio y procesamiento.</li>
      <li><strong>Repositories</strong>: acceso y persistencia de datos.</li>
      <li><strong>App</strong>: orquestación y uso de las demás capas.</li>
    </ul>
    <p>Esto mejora la mantenibilidad y permite cambiar la fuente de datos sin modificar la lógica de negocio.</p>
  </div>

  <div class="box">
    <h2>🚀 Uso rápido</h2>
    <pre>python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py</pre>
  </div>

  <div class="box">
    <h2>🧪 Ejecutar pruebas</h2>
    <pre>python -m pytest tests/test_main.py -v</pre>
    <p>Opcional:</p>
    <pre>python -m pytest tests/test_main.py --cov=src --cov=utils</pre>
  </div>

  <div class="box">
    <h2>📌 Cambios destacados de la versión</h2>
    <ul>
      <li>Nuevo diseño por capas: <code>models/</code>, <code>services/</code> y <code>repositories/</code>.</li>
      <li><code>app.py</code> simplificado para ejecutar un flujo modular.</li>
      <li>Modelos con validación y serialización.</li>
      <li>Servicios independientes de negocio.</li>
      <li>Repositorios que abstraen la persistencia de datos.</li>
      <li>Versión actualizada a <code>2.0.0</code>.</li>
    </ul>
  </div>

  <div class="box">
    <h2>💡 Beneficios</h2>
    <ul>
      <li>Mejor organización del código.</li>
      <li>Pruebas más fáciles de mantener.</li>
      <li>Separación clara de responsabilidades.</li>
      <li>Listo para ampliar con base de datos real.</li>
      <li>Menos lógica en el archivo principal.</li>
    </ul>
  </div>

  <div class="box">
    <h2>📄 Documentación</h2>
    <ul>
      <li><code>docs/ARCHITECTURE.txt</code> - Explica la arquitectura por capas.</li>
      <li><code>docs/INSTALLATION.txt</code> - Guía de instalación.</li>
      <li><code>docs/USAGE.txt</code> - Uso de la aplicación.</li>
      <li><code>docs/TESTING.txt</code> - Ejecución de pruebas.</li>
    </ul>
  </div>

  <div class="box">
    <h2>📄 Licencia</h2>
    <p>MIT License - Libre para usar en proyectos personales y educativos.</p>
  </div>

  <footer>
    <p>© Python Main - Arquitectura por Capas</p>
  </footer>
</body>
</html>
