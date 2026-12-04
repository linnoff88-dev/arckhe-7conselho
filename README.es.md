?# 7conselho

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

[![7conselho](https://linnoff88-dev.github.io/arckhe-7conselho/guia/)](https://linnoff88-dev.github.io/arckhe-7conselho/

## Qué es

7conselho es un kit gratuito de agentes para analizar decisiones con cuatro consejos temáticos: estrategia, tecnología de IA, visión de futuro y gestión empresarial. Está dirigido a creadores, profesionales y responsables de gestión que necesitan comparar alternativas antes de actuar. Cada consejo reúne siete perfiles de análisis y un presidente que organiza opiniones, críticas y una recomendación con condiciones. Para usarlo, abre los archivos en un asistente como Claude Code o Codex, mediante tu suscripción, y describe la decisión.

**[Abrir la guía de uso](https://linnoff88-dev.github.io/arckhe-7conselho/

## Los cuatro consejos

### Estrategia emprendedora (`original`)

Jeff Bezos, Paul Graham, Alex Hormozi, Gary Vaynerchuk, Dan Martell, Gino Wickman, Warren Buffett.

Comparar opciones de producto, crecimiento, ejecución y tesorería.

### Tecnología de IA (`ia`)

Andrew Ng, Fei-Fei Li, Andrej Karpathy, Yann LeCun, Geoffrey Hinton, Yoshua Bengio, Demis Hassabis.

Elegir arquitectura, evaluar prototipos y planificar la adopción de IA.

### Visión de futuro (`futuro`)

Amy Webb, Jane McGonigal, Kevin Kelly, Ray Kurzweil, Peter Diamandis, Yuval Noah Harari, Donella Meadows.

Explorar escenarios, señales de cambio y decisiones sólidas ante la incertidumbre.

### Gestión empresarial (`gestao`)

Peter Drucker, W. Edwards Deming, Michael Porter, Clayton Christensen, Jim Collins, Amy Edmondson, Andy Grove.

Decidir sobre estrategia, calidad, equipos y ejecución empresarial.

## Usar ahora

Descarga el proyecto, abre la carpeta en el asistente y envía:

```text
Lee skills/arckhe-7conselho/SKILL.md y dirige el consejo ia.
Mi decisión es: [describe el caso].
```

Sustituye `ia` por `original`, `futuro` o `gestao`. Completa [el briefing](templates/briefing.md) (en portugués) con alternativas, evidencias, presupuesto, plazo y criterios de éxito.

La fuente única de la skill está en `skills/arckhe-7conselho/` (en portugués). Las carpetas `.agents/skills/` y `.claude/skills/` apuntan a ella. Si el entorno no reconoce estos accesos directos, la petición explícita de leer el archivo anterior funciona sin instalación global.

## Cómo funciona

1. El presidente selecciona el consejo y fija el briefing.
2. Cada perfil prepara su opinión; los subagentes, cuando están disponibles y autorizados, reciben contextos separados.
3. Los perfiles critican las alternativas y su propia preferencia.
4. Vuelven a votar; el presidente registra los desacuerdos, las condiciones y el siguiente experimento.

Sin subagentes, la sesión debe declarar que las perspectivas fueron simuladas por un único agente. No se debe llamar a esta simulación opiniones independientes.

## Resultados y límites

La sesión genera `briefing.md`, `rodada-1.md`, `rodada-2.md`, `rodada-3.md` y `relatorio.md` en una carpeta propia dentro de `sessoes/`. Git ignora esa carpeta para evitar publicar decisiones privadas.

Los nombres son inspiraciones temáticas. Las personas reales no participan ni respaldan las opiniones. Los 21 nuevos perfiles tienen referencias públicas iniciales; las preguntas y los métodos de análisis son de elaboración propia, sin prometer reproducir la obra completa de los especialistas. Los siete perfiles originales parten del briefing del usuario.

Las puntuaciones no son probabilidades. El consejo puede abstenerse, pedir datos o recomendar posponer. No ejecuta acciones empresariales automáticamente.

Versión 0.2.0: cuatro consejos y 28 perfiles. Guía y README en PT/EN/ES; agentes y briefing en portugués. La página no ejecuta IA. El panel de historial, la exportación a PDF y la colección exhaustiva por especialista son mejoras futuras.

## Verificación

```bash
python3 tools/validar.py
```

El validador comprueba la composición de los consejos, los archivos, las referencias locales, los idiomas y los recursos de la guía. Esto no mide la calidad de las decisiones: sigue siendo necesaria una prueba piloto con datos reales.
