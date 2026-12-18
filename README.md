![BrandKit Community — Open to everyone](branding/banner-community.svg)

<div align="center">

# ◈ BRANDKIT
### COMMUNITY EDITION

**Professional brand identity. Open to everyone.**

[![Version](https://img.shields.io/badge/version-1.1.0--candidate-222222?style=flat-square)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-MIT-16803c?style=flat-square)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/standard-Agent%20Skills-555555?style=flat-square)](https://agentskills.io/)
[![Python](https://img.shields.io/badge/validator-Python%203.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](brandkit-community/scripts/validate_delivery.py)

[English](#english) · [Español](#español) · [Professional](#-professional-edition) · [Solidarity / Acceso solidario](#solidarity)

Created by **CodeLewix / KREACTIVA**

</div>

---

## English

BrandKit Community is a free, open-source Agent Skill that guides compatible AI agents through a structured essential brand identity workflow. Start with a brief or an approved logo and build a consistent visual system.

### ✦ What you can create

![Five foundations of BrandKit Community](branding/identity-system.svg)

*Conceptual overview of the Community workflow — not a generated client project.*


| Capability | Deliverables |
| --- | --- |
| 🎯 Brand strategy | Audience, positioning, personality and constraints |
| ◈ Logo system | Approved master and applicable essential variants |
| 🎨 Color system | HEX/RGB, usage roles and text contrast checks |
| 🔤 Typography | Families, hierarchy, sources and redistribution licenses |
| 📖 Brand guide | Concise identity guidelines and misuse guidance |
| 🛡️ Quality control | Manifest, provenance, approvals and structural validation |

### ⚡ Quick start

With a compatible Agent Skills CLI:

```bash
npx skills add codelewix/BrandKit-Free
```

Alternatively, follow your agent's instructions for installing the [skill directory](brandkit-community/).

**Example prompt**

> Use BrandKit Community to develop the visual identity of [brand], a business specializing in [activity]. Preserve any attached approved logo.

### ⚙️ How it works

![From brief to delivery](branding/production-flow.svg)

*Human approval and validation remain required.*


```mermaid
flowchart LR
    A[Brief] --> B[Identity proposal]
    B --> C[Approval]
    C --> D[Deliverables]
    D --> E[Review and validation]
    E -->|Corrections| D
    E -->|Pass| F[Delivery]
```

BrandKit uses progressive disclosure: a concise SKILL.md, specialized references, reusable assets and an executable validator.

### ◇ Professional edition

| Capability | Community | Professional |
| --- | --- | --- |
| Essential brand identity | ✓ | ✓ |
| Logo, colors and typography | ✓ | ✓ |
| Quality and licensing checks | ✓ | ✓ |
| Corporate stationery | — | Expanded scope |
| Editorial and corporate templates | — | Expanded scope |
| Packaging and advanced digital systems | — | Planned expanded scope |
| Advanced Brand DNA and design tools | — | In development |

BrandKit Professional is the commercial edition intended for complete corporate identity projects. Professional 4.0 is in development; availability and final capabilities will be announced after testing.

### 🛠️ Requirements and limitations

A compatible host agent with appropriate file and rendering tools is required. Python 3.10+ is needed for the structural validator; network access may be needed to obtain permitted fonts. BrandKit is not a standalone graphics generator. Native editability, vectorization and export depend on the host. Structural validation does not certify visual quality, trademark clearance or print readiness.

---

## Español

BrandKit Community es una skill gratuita y de código abierto que guía a agentes de IA compatibles para desarrollar una identidad visual esencial a partir de un brief o un logotipo aprobado.

### ✦ Qué puedes crear

| Capacidad | Entregables |
| --- | --- |
| 🎯 Estrategia | Público, posicionamiento y personalidad |
| ◈ Logotipos | Maestro aprobado y variantes esenciales aplicables |
| 🎨 Color | HEX/RGB, usos y contraste de texto |
| 🔤 Tipografía | Familias, jerarquía, fuentes y licencias |
| 📖 Manual | Guía breve de identidad y usos incorrectos |
| 🛡️ Calidad | Inventario, procedencia, aprobaciones y validación estructural |

### ⚡ Instalación

```bash
npx skills add codelewix/BrandKit-Free
```

**Prompt de ejemplo**

> Utiliza BrandKit Community para desarrollar la identidad visual de [marca], dedicada a [actividad]. Conserva el logotipo aprobado adjunto, si existe.

### ◇ Edición Professional

La edición comercial ampliada está orientada a proyectos de identidad corporativa completa, papelería, editorial, packaging, plantillas corporativas e identidad digital avanzada. Professional 4.0 está en desarrollo; anunciaremos su disponibilidad y capacidades finales después de las pruebas.

Community conserva los controles de calidad y licencias. La diferencia está en el alcance, no en ofrecer deliberadamente una experiencia inferior.

### 🛠️ Requisitos y limitaciones

Requiere un agente compatible con herramientas de archivos y renderizado. Python 3.10+ para el validador; puede requerir Internet para obtener fuentes autorizadas. No es un generador gráfico autónomo. La vectorización, edición nativa y exportación dependen del entorno. La validación estructural no certifica calidad visual, marcas registradas ni preparación para imprenta.

---

## Visual identity / Identidad visual

Our open-source Community edition shares the BrandKit family identity: orange geometric monogram, warm ivory, dark olive, and restrained editorial typography. [View the editable artwork and visual guidelines](branding/BRAND_GUIDELINES.md).

La edición Community comparte la identidad visual de BrandKit. [Consulta el manual y los SVG editables](branding/BRAND_GUIDELINES.md). Estos gráficos representan la identidad de **BrandKit**, no las marcas creadas por sus usuarios.

## 📂 Project structure / Estructura

```text
brandkit-community/
├── SKILL.md
├── LICENSE
├── references/
├── assets/
└── scripts/
tests/
evals/
examples/
```

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Evaluation protocol](evals/README.md)

**Status / Estado:** Community 1.1.0 release candidate. Automated checks and real-agent acceptance results are not yet confirmed. / Candidato a lanzamiento; resultados de pruebas automatizadas y con agentes reales pendientes de confirmación.

---

<a id="solidarity"></a>

<div align="center">

## ♡ Design should be accessible to everyone
### El diseño debe ser accesible para todos

</div>

**A personal message from the creator**

If you are a student, independent creator, nonprofit organization or entrepreneur with limited financial resources and cannot afford BrandKit Professional, please reach out to me. We can discuss a special discount or an alternative arrangement. I want to help people who need these tools but cannot afford them.

**Un mensaje personal del creador**

Si eres estudiante, creador independiente, emprendedor u organización sin ánimo de lucro y no cuentas con los recursos para adquirir BrandKit Professional, escríbeme. Podemos conversar, negociar un precio especial o buscar una alternativa que se adapte a tus posibilidades. Quiero ayudar a quienes necesitan estas herramientas y no tienen cómo pagarlas.

No sensitive financial documents are required to start a conversation. / No necesitas enviar documentos financieros sensibles para iniciar una conversación.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-CodeLewix-181717?style=for-the-badge&logo=github)](https://github.com/codelewix)
[![Portfolio](https://img.shields.io/badge/Contact-Portfolio-333333?style=for-the-badge)](https://kevinosdev.vercel.app/)

**CodeLewix · KREACTIVA**

© 2026 · Community released under the [MIT License](LICENSE).

</div>
