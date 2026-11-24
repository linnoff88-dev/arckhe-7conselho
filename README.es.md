# 7conselho

**[PortuguÃªs](README.md) Â· [English](README.en.md) Â· [EspaÃ±ol](README.es.md)**

[![7conselho](guia/assets/banner-es.jpg)](https://linnoff88-dev.github.io/

## QuÃ© es

7conselho es un kit gratuito de agentes para analizar decisiones con cuatro consejos temÃ¡ticos: estrategia, tecnologÃ­a de IA, visiÃ³n de futuro y gestiÃ³n empresarial. EstÃ¡ dirigido a creadores, profesionales y responsables de gestiÃ³n que necesitan comparar alternativas antes de actuar. Cada consejo reÃºne siete perfiles de anÃ¡lisis y un presidente que organiza opiniones, crÃ­ticas y una recomendaciÃ³n con condiciones. Para usarlo, abre los archivos en un asistente como Claude Code o Codex, mediante tu suscripciÃ³n, y describe la decisiÃ³n.

**[Abrir la guÃ­a de uso](https://linnoff88-dev.github.io/

## Los cuatro consejos

### Estrategia emprendedora (`original`)

Jeff Bezos, Paul Graham, Alex Hormozi, Gary Vaynerchuk, Dan Martell, Gino Wickman, Warren Buffett.

Comparar opciones de producto, crecimiento, ejecuciÃ³n y tesorerÃ­a.

### TecnologÃ­a de IA (`ia`)

Andrew Ng, Fei-Fei Li, Andrej Karpathy, Yann LeCun, Geoffrey Hinton, Yoshua Bengio, Demis Hassabis.

Elegir arquitectura, evaluar prototipos y planificar la adopciÃ³n de IA.

### VisiÃ³n de futuro (`futuro`)

Amy Webb, Jane McGonigal, Kevin Kelly, Ray Kurzweil, Peter Diamandis, Yuval Noah Harari, Donella Meadows.

Explorar escenarios, seÃ±ales de cambio y decisiones sÃ³lidas ante la incertidumbre.

### GestiÃ³n empresarial (`gestao`)

Peter Drucker, W. Edwards Deming, Michael Porter, Clayton Christensen, Jim Collins, Amy Edmondson, Andy Grove.

Decidir sobre estrategia, calidad, equipos y ejecuciÃ³n empresarial.

## Usar ahora

Descarga el proyecto, abre la carpeta en el asistente y envÃ­a:

```text
Lee skills/7conselho/SKILL.md y dirige el consejo ia.
Mi decisiÃ³n es: [describe el caso].
```

Sustituye `ia` por `original`, `futuro` o `gestao`. Completa [el briefing](templates/briefing.md) (en portuguÃ©s) con alternativas, evidencias, presupuesto, plazo y criterios de Ã©xito.

La fuente Ãºnica de la skill estÃ¡ en `skills/7conselho/` (en portuguÃ©s). Las carpetas `.agents/skills/` y `.claude/skills/` apuntan a ella. Si el entorno no reconoce estos accesos directos, la peticiÃ³n explÃ­cita de leer el archivo anterior funciona sin instalaciÃ³n global.

## CÃ³mo funciona

1. El presidente selecciona el consejo y fija el briefing.
2. Cada perfil prepara su opiniÃ³n; los subagentes, cuando estÃ¡n disponibles y autorizados, reciben contextos separados.
3. Los perfiles critican las alternativas y su propia preferencia.
4. Vuelven a votar; el presidente registra los desacuerdos, las condiciones y el siguiente experimento.

Sin subagentes, la sesiÃ³n debe declarar que las perspectivas fueron simuladas por un Ãºnico agente. No se debe llamar a esta simulaciÃ³n opiniones independientes.

## Resultados y lÃ­mites

La sesiÃ³n genera `briefing.md`, `rodada-1.md`, `rodada-2.md`, `rodada-3.md` y `relatorio.md` en una carpeta propia dentro de `sessoes/`. Git ignora esa carpeta para evitar publicar decisiones privadas.

Los nombres son inspiraciones temÃ¡ticas. Las personas reales no participan ni respaldan las opiniones. Los 21 nuevos perfiles tienen referencias pÃºblicas iniciales; las preguntas y los mÃ©todos de anÃ¡lisis son de elaboraciÃ³n propia, sin prometer reproducir la obra completa de los especialistas. Los siete perfiles originales parten del briefing del usuario.

Las puntuaciones no son probabilidades. El consejo puede abstenerse, pedir datos o recomendar posponer. No ejecuta acciones empresariales automÃ¡ticamente.

VersiÃ³n 0.2.0: cuatro consejos y 28 perfiles. GuÃ­a y README en PT/EN/ES; agentes y briefing en portuguÃ©s. La pÃ¡gina no ejecuta IA. El panel de historial, la exportaciÃ³n a PDF y la colecciÃ³n exhaustiva por especialista son mejoras futuras.

## VerificaciÃ³n

```bash
python3 tools/validar.py
```

El validador comprueba la composiciÃ³n de los consejos, los archivos, las referencias locales, los idiomas y los recursos de la guÃ­a. Esto no mide la calidad de las decisiones: sigue siendo necesaria una prueba piloto con datos reales.
