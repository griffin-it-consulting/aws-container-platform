<div align="center">

<a href="https://github.com/griffin-it-consulting"><img src="assets/banner.es.png" alt="AWS 03/07 · AWS Container Platform" width="100%"></a>

# AWS Container Platform

**¿Cómo verificar que un servicio de ECS recibe tráfico desde el balanceador?**

[![Estado de las pruebas](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml)

[English](README.md) · [Evidencia (6)](#probada-en-aws) · [Arquitectura](#arquitectura) · [Pruébala](#pruébala) · [Alcance](#alcance) · [Contacto](#contacto)

</div>

## Probada en AWS

**Dos tareas de Fargate** pasaron los controles de estado. Las rutas `/health` y `/ready` devolvieron **HTTP 200**.

26 dic 2026 · AWS CloudShell · `us-east-1` · Código base [`856134d`](https://github.com/griffin-it-consulting/aws-container-platform/commit/856134da1a27ba1ee9b2e3c9f66c930c5279ec33)

<p><a href="assets/aws-test/01-despliegue-y-pruebas.png">
  <picture>
    <source media="(max-width: 700px)" srcset="assets/evidence-mobile-es.svg">
    <img src="assets/evidence-es.svg" width="100%" alt="Resumen de la prueba · AWS FARGATE · 2 / 2 destinos saludables. /health HTTP 200. /ready HTTP 200. /nada HTTP 404.">
  </picture>
</a></p>

[Captura original · 1305 × 755](https://raw.githubusercontent.com/griffin-it-consulting/aws-container-platform/main/assets/aws-test/01-despliegue-y-pruebas.png) · [Modo cine](https://griffin-it-consulting.github.io/?lang=es#evidence-container-platform) · [Registro de validación](VALIDATION.md#aws-test--2026-12-26)

<details>
<summary><b>Ver las 6 capturas originales</b></summary>

**01 · Estado del servicio y respuestas HTTP**

[![CloudShell muestra dos destinos saludables y las respuestas de cuatro rutas HTTP tras el despliegue.](assets/aws-test/01-despliegue-y-pruebas.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-container-platform/main/assets/aws-test/01-despliegue-y-pruebas.png)

[PNG · 1305 × 755](assets/aws-test/01-despliegue-y-pruebas.png) · [Modo cine](https://griffin-it-consulting.github.io/?lang=es#evidence-container-platform)

**02 · Estado de las tareas de Fargate**

[![Estado de las tareas de Fargate](assets/aws-test/03-tareas-saludables.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-container-platform/main/assets/aws-test/03-tareas-saludables.png)

[PNG · 1305 × 755](assets/aws-test/03-tareas-saludables.png) · [Modo cine](https://griffin-it-consulting.github.io/?lang=es#evidence-container-platform/2)

**03 · Balanceador de carga**

[![Balanceador de carga](assets/aws-test/04-balanceador.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-container-platform/main/assets/aws-test/04-balanceador.png)

[PNG · 1305 × 755](assets/aws-test/04-balanceador.png) · [Modo cine](https://griffin-it-consulting.github.io/?lang=es#evidence-container-platform/3)

**Otras capturas**

- [Servicio de ECS con dos tareas](assets/aws-test/02-servicio-ecs.png) · 1305 × 755
- [Registro ECR. También aparece la demostración DevSecOps](assets/aws-test/05-registro-ecr.png) · 1305 × 755
- [Retiro de recursos y comprobaciones finales](assets/aws-test/06-eliminado-y-comprobado.png) · 1305 × 755

</details>

- **Rutas** · La ruta inexistente devolvió 404. La imagen se fijó por su digest en ECR. [Registro](VALIDATION.md#aws-test--2026-12-26)
- **Limpieza** · 50 recursos creados y 50 eliminados con Terraform. [Captura](assets/aws-test/06-eliminado-y-comprobado.png)
- **Seguridad** · Checkov, Gitleaks y Trivy. El informe de referencia documenta 6 comprobaciones fallidas en Checkov. [Análisis](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/52077167005) · [Hallazgos](VALIDATION.md#remaining-checkov-findings)

> **Límite de la prueba.** La prueba usó HTTP restringido. Falta medir latencia y recuperación bajo carga. [Alcance](#alcance)

<details>
<summary><b>Resultados y condiciones de la prueba</b></summary>

**Las dos tareas de Fargate respondieron al balanceador.** El servicio devolvió `200` en `/`, `/health` y `/ready`, y `404` en una ruta inexistente. La prueba usó HTTP con acceso restringido a dos direcciones. No midió el rendimiento bajo carga.

| Qué se probó | Resultado |
| --- | --- |
| Servicio | Dos contenedores Fargate en ejecución, ambos sanos detrás del balanceador |
| Imagen | Construida, guardada en ECR e iniciada por su digest exacto |
| Respuestas | `/`, `/health` y `/ready` devolvieron 200. Una ruta inexistente devolvió 404 |
| Eliminación | 50 recursos creados y 50 eliminados |

Prueba temporal en la cuenta del autor con datos de demostración. El entorno se retiró el mismo día. El registro de validación detalla los ajustes de la copia de prueba y los recursos eliminados.

La primera línea conserva el fragmento de un error de política anterior. Las comprobaciones HTTP corresponden al servicio ya desplegado.

</details>

### Verificación en GitHub Actions

[Pruebas automatizadas](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/52077167005) · [Seguridad](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/52077167005) · [d3abfd7](https://github.com/griffin-it-consulting/aws-container-platform/commit/d3abfd7a6090dc7040acd0bd846f0f0df33a06c9)

<details>
<summary><b>Ejecución de referencia y metodología</b></summary>

**GitHub Actions** · [Construcción, arranque y apagado del contenedor de referencia](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/51960439846) · [61fc817](https://github.com/griffin-it-consulting/aws-container-platform/commit/61fc817f08a8154fe86893f77ce840157eec055c)

Estas comprobaciones no despliegan recursos. La captura de CloudShell corresponde a una prueba independiente.

</details>

## Arquitectura

![Ruta de la solicitud · demostración HTTP. Cliente de prueba → Application LB → ECS Fargate. Distribución de la imagen · por digest. Amazon ECR → Amazon ECS → Fargate.](assets/architecture-es.svg)

**¿Qué demuestra una respuesta correcta?** El balanceador detectó dos destinos saludables. Las rutas de salud y disponibilidad devolvieron `200`. La prueba no midió la capacidad bajo carga.

**Próxima validación.** Retirar una tarea en un entorno de prueba y medir errores, latencia p95 y tiempo de recuperación durante el reemplazo.

[Vista de arquitectura](assets/architecture-es.svg) · [Código](terraform/stacks/runtime/main.tf) · [Integración](terraform/modules/service/main.tf) · [Ver captura relacionada](assets/aws-test/03-tareas-saludables.png)

Los contenedores se ejecutan en Amazon ECS Fargate, en subredes privadas y sin direcciones IP públicas. Los usuarios llegan a ellos por un balanceador opcional, que puede usar HTTPS, un nombre de dominio y un firewall de aplicaciones web. La base de datos PostgreSQL (RDS) y los archivos compartidos (EFS) son opcionales y quedan en subredes separadas.

[12 diagramas](architecture/diagrams/README.md) · [Decisiones de diseño](ARCHITECTURE-DECISIONS.md) · [Modelo de amenazas](architecture/threat-model/README.md) · [Vista general](architecture/diagrams/high-level.png)

<details>
<summary><b>Detalles técnicos</b></summary>

- **Red.** Una VPC nueva en dos o tres zonas de disponibilidad, o tus subredes existentes. Salida mediante endpoints de VPC, un NAT gateway por zona o tu propia ruta.
- **Imágenes.** Amazon ECR o un registro externo, fijadas por digest. Configuración para Linux X86_64 y ARM64.
- **Despliegue.** Actualización gradual con el circuit breaker de ECS. Volver a una imagen anterior requiere un plan nuevo, aprobado explícitamente.
- **Escalamiento.** Independiente para cada servicio. Terraform controla la capacidad fija. En los servicios con escalamiento, Terraform controla los límites y el objetivo de escalamiento controla el número deseado.
- **Permisos.** Roles de ejecución y de tarea separados por servicio. Acceso de GitHub Actions mediante OIDC, con políticas IAM que aporta el dueño de la cuenta.
- **Operación.** Registros en CloudWatch y, de forma opcional, alarmas, Container Insights y AWS Backup.
- **Perfiles.** `starter` (un servicio), `professional` (varios servicios con escalamiento) y `enterprise` (mayor retención de registros y entornos separados) son configuraciones iniciales del mismo código.
- **Integración.** Puede usar las salidas de [AWS Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/README.es.md) y los digests de imagen de [AWS DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/README.es.md).

[Terraform](terraform/README.md) · [Operación](docs/OPERATIONS.md) · [Versiones y hashes de las herramientas](versions.lock) · [AWS Well-Architected](docs/WELL-ARCHITECTED.md)

| Carpeta | Contenido |
| --- | --- |
| [container_platform](container_platform/) | Herramienta de línea de comandos: configuración, capacidad, entrega y empaquetado |
| [terraform](terraform/) | Cuatro stacks y módulos compartidos |
| [examples](examples/) | Aplicación HTTP de muestra y configuraciones |
| [tests](tests/) | Pruebas de configuración, seguridad de uso, HTTP y empaquetado |
| [workflows](.github/workflows/) | Comprobaciones automáticas, empaquetado y entrega en AWS |

</details>

<details>
<summary><b>Problema, decisiones y entregables</b></summary>

## El problema

Tu aplicación ya funciona en un contenedor y quieres llevarla a AWS. Antes de aprobarlo, alguien tiene que responder:

- ¿Cuánta CPU y memoria reservará en un día normal y cuánta en su límite?
- ¿Qué quedará accesible desde Internet y qué seguirá siendo privado?
- ¿Quién puede cambiarla y cómo se vuelve a la versión anterior?
- ¿Qué recursos aparecerán en la factura de AWS?

Cuando las respuestas están solo en la cabeza de alguien o en la consola de AWS, es difícil revisarlas.

## Qué entrega esta demostración

Es un ejemplo completo, con una aplicación de muestra, de cómo dejar esas decisiones por escrito, comprobarlas y conversarlas antes de crear algo en AWS.

| Pregunta | Qué puedes revisar |
| --- | --- |
| ¿Cuánta capacidad? | Un informe con el mínimo, lo deseado y el máximo de tareas, CPU y memoria de cada servicio |
| ¿Qué queda expuesto? | Código Terraform que mantiene los contenedores en subredes privadas, con un balanceador opcional delante |
| ¿Quién cambia qué? | Cuatro stacks de Terraform separados: almacenamiento del estado, infraestructura compartida, datos y servicios en ejecución |
| ¿Cómo se controlan los cambios? | Imágenes fijadas a una versión exacta y despliegues que exigen aprobar un plan concreto |
| ¿Cuánto costará? | Una [estimación de costos](COST-ESTIMATION.md) con sus supuestos y lo que deja fuera |
| ¿Qué sigue pendiente? | [Seis hallazgos de seguridad](VALIDATION.md#remaining-checkov-findings), a la vista y sin ocultar |

</details>

## Pruébala

Calcula la CPU y la memoria de los servicios de ejemplo y valida su configuración en local.

<details>
<summary><b>Reproducir la prueba local paso a paso</b></summary>

Todo esto se ejecuta en tu computador. Necesitas Git y Python 3.10–3.14. No hace falta una cuenta de AWS y no se crea nada en AWS.

**Windows (PowerShell)**

```powershell
git clone https://github.com/griffin-it-consulting/aws-container-platform.git
cd aws-container-platform
.\scripts\install.ps1
.\.venv\Scripts\python.exe -m container_platform capacity --config examples/multi-service/platform.yaml
.\.venv\Scripts\python.exe -m container_platform validate
```

Si PowerShell bloquea el instalador, usa `powershell -ExecutionPolicy Bypass -File .\scripts\install.ps1`. Se aplica solo a ese comando.

**Linux (Bash)**

```bash
git clone https://github.com/griffin-it-consulting/aws-container-platform.git
cd aws-container-platform
bash scripts/install.sh
.venv/bin/python -m container_platform capacity --config examples/multi-service/platform.yaml
.venv/bin/python -m container_platform validate
```

El comando `capacity` lee un ejemplo con tres servicios ficticios. Sus totales son:

| | Tareas | Unidades de CPU | Memoria |
| --- | ---: | ---: | ---: |
| Operación normal | 5 | 1.280 | 2.560 MiB |
| En el límite configurado | 9 | 2.304 | 4.608 MiB |

1.024 unidades de CPU equivalen a una vCPU. Estas cifras son lo que reserva la configuración. No incluyen las tareas adicionales que se ejecutan brevemente durante una actualización, el consumo real ni los precios.

El comando `validate` comprueba la configuración y ejecuta las pruebas de Python. Para cambiar el ejemplo o usar tu propio contenedor, consulta la [guía operativa](docs/GUIA-OPERATIVA.es.md), el [inicio rápido completo](QUICKSTART.md) y la [guía de configuración](docs/CONFIGURATION.md#bring-your-own-container) (estas dos últimas, en inglés).

</details>

## Alcance

[Registro completo de validación](VALIDATION.md) · Cobertura, riesgos y comprobaciones pendientes

<details>
<summary><b>Cobertura, validaciones anteriores y limitaciones</b></summary>

**Esto es una demostración con datos ficticios.** La aplicación, los nombres de los servicios y las configuraciones son ejemplos. No provienen de un cliente y este repositorio no presenta resultados de clientes.

**Qué se validó.** El [25 de diciembre de 2026](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/51781880128), GitHub Actions aprobó:

- 14 pruebas de Python y HTTP, y seis pruebas de Terraform con un proveedor AWS simulado.
- La instalación en Linux con `install.sh` en un equipo limpio.
- Análisis de código, de secretos y de vulnerabilidades.
- La construcción del contenedor de muestra, su arranque, la comprobación de que responde y su parada.

Las mismas comprobaciones se ejecutan en cada cambio.

**Qué sigue pendiente.** Checkov, un analizador de seguridad para Terraform, registra 164 comprobaciones aprobadas y seis fallidas, sin omitir ninguna. La comprobación automática acepta solo esos [seis hallazgos documentados](VALIDATION.md#remaining-checkov-findings) y falla ante cualquier otro.

**Qué no se ha probado en AWS**

- HTTPS en el balanceador.
- El bootstrap, las bases de datos RDS, el almacenamiento EFS ni el NAT.
- El acceso de GitHub a AWS (OIDC). Los workflows de entrega en AWS y de empaquetado no tienen ejecuciones registradas.
- El escalamiento automático, la caída de una zona de disponibilidad ni la vuelta a una versión anterior.
- El respaldo y la recuperación de datos.

**Otros límites**

- No incluye despliegue blue/green ni firma de imágenes (Cosign).
- Las versiones de los analizadores de Python están fijadas, pero no las de sus propias dependencias. Los resultados pueden variar con el tiempo.
- Capacidad, disponibilidad, seguridad y recuperación deben probarse con tu aplicación y en tu cuenta antes de usarla en producción.

**Costos y seguridad.** Ejecutarla en tu computador no genera cargos de AWS. La herramienta comienza en Development Mode, que bloquea las operaciones en AWS antes de usar credenciales. Desplegarla sí generaría cargos para el dueño de la cuenta: lee antes la [estimación de costos](COST-ESTIMATION.md), las [notas de seguridad](SECURITY.md) y la [guía de despliegue](docs/DEPLOYMENT.md). Los planes que eliminan o reemplazan recursos se rechazan y requieren un procedimiento de recuperación aparte.

</details>

## Contacto

Elige un servicio e indica su tráfico máximo y el objetivo de latencia.

**[Solicitar una revisión](https://griffin-it-consulting.github.io/?lang=es#contacto)** · [Email](mailto:emanuelgm1998@gmail.com)

[Piloto propuesto](COMMERCIAL-BRIEF.es.md) · [Qué cubre el código](PRODUCT.md) · [Comparar soluciones](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.es.md) · [Versión 1.0.0 (preliminar)](https://github.com/griffin-it-consulting/aws-container-platform/releases/tag/v1.0.0)

**Licencia.** [Solo evaluación](LICENSE). Puedes leer el código y probarlo para evaluarlo. El uso comercial, el uso en producción y la redistribución requieren un acuerdo escrito con el autor. No es una licencia de código abierto.

Alcance, precio y soporte se acuerdan por separado. Este repositorio no incluye un servicio gestionado ni un acuerdo de nivel de servicio (SLA). El proyecto es independiente y no está afiliado a AWS ni avalado por AWS.

## Autor

**Emanuel G.Michea** · [GitHub](https://github.com/griffin-it-consulting) · [LinkedIn](https://www.linkedin.com/in/emanuel-g-michea-b6b202449/) · [Griffin IT Consulting](https://griffin-it-consulting.github.io/?lang=es)

<p>
<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" alt="" height="30" align="middle">&nbsp; AWS Certified Developer – Associate</a><br>
<a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" alt="" height="30" align="middle">&nbsp; CompTIA Security+ ce</a><br>
<a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6"><img src="assets/amd-rocm-associate.png" alt="" height="30" align="middle">&nbsp; AMD ROCm Certified Associate</a>
</p>

<p>
<a href="https://www.credly.com/users/emanuel-gonzalez-michea/badges/credly"><img src="assets/credly.png" alt="Credly by Pearson" height="17" align="middle"></a>
</p>

---

<div align="center">

[02 · DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/README.es.md) &nbsp; → &nbsp; **03 / 07** &nbsp; → &nbsp; [04 · Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/README.es.md)

</div>
