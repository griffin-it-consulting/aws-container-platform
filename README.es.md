<img src="assets/banner.es.png" alt="Griffin IT Consulting™ · SERIE AWS 03 / 07 · Container Platform · Contenedores privados · ECS Fargate · ALB · ECR · Emanuel G. Michea" width="100%">

# Contenedores privados en ECS Fargate con Terraform

[English](README.md) · **Español** · [Portafolio AWS](https://griffin-it-consulting.github.io/?lang=es#projects) · [![Pruebas](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml)

- **Problema:** publicar una aplicación en contenedor sin exponer los servidores ni perder el control de qué versión corre.
- **Qué construí:** la red, el registro de imágenes, el servicio y el balanceador, más una herramienta que revisa cada plan antes de aplicarlo.
- **Tecnologías:** Terraform, ECS Fargate, Application Load Balancer, ECR, Python y GitHub Actions.
- **Resultado:** en AWS, 2 de 2 contenedores sanos y respuestas correctas. Se crearon 50 recursos y se borraron los 50.
- **Límite:** fue una prueba corta por HTTP, abierta a dos direcciones. HTTPS, autoescalado y carga no se han probado en AWS.

<a id="arquitectura"></a>

## Qué se desplegó y qué falta

![Un Application Load Balancer dirige tráfico HTTP a dos tareas privadas de Fargate. La imagen de ECR se fija por digest. HTTPS y escalado son opcionales.](assets/architecture-es.svg)

**Capacidad y resiliencia.** El balanceador distribuye las solicitudes entre tareas privadas de Fargate en dos zonas de disponibilidad. Ambos destinos superaron las comprobaciones HTTP. Queda por medir si una sola tarea puede sostener toda la carga mientras ECS reemplaza la otra.

**Criterios de aceptación.** La [política de escalado](examples/https-autoscaling/platform.yaml) fija un objetivo de CPU promedio del 60 %. En la [prueba de carga prevista en AWS](docs/HTTPS-Y-CARGA.es.md), el servicio debe superar las dos tareas sin exceder seis, mantener los errores en un 1 % o menos durante el aumento de capacidad y volver a dos tareas al bajar la carga.

[Ampliar diagrama](assets/architecture-es.svg) · [Detalle técnico](architecture/diagrams/README.md) · [Implementación](terraform/stacks/runtime/main.tf) · [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/)

<a id="probada-en-aws"></a>

## Probada en AWS

[![CloudShell muestra dos destinos sanos y cuatro respuestas HTTP después del despliegue](assets/aws-test-4k/01-despliegue-y-pruebas.png)](assets/aws-test-4k/01-despliegue-y-pruebas.png)

<details>
<summary>Ver las 6 capturas · 4K</summary>

1. [Disponibilidad del servicio](assets/aws-test-4k/01-despliegue-y-pruebas.png)
2. [Tareas en ejecución](assets/aws-test-4k/03-tareas-saludables.png)
3. [Entrada de tráfico al servicio](assets/aws-test-4k/04-balanceador.png)
4. [Servicio en ejecución](assets/aws-test-4k/02-servicio-ecs.png)
5. [Registro de contenedores](assets/aws-test-4k/05-registro-ecr.png)
6. [Eliminación y comprobación final](assets/aws-test-4k/06-eliminado-y-comprobado.png)

[Archivo de pruebas](docs/DETALLES.es.md#aws-4k)

</details>

`/`, `/health` y `/ready` devolvieron 200. Una ruta desconocida devolvió 404. [Registro completo](VALIDATION.md#aws-test--2026-12-26) · [Más capturas](docs/DETALLES.es.md#probada-en-aws)

## Cómo probarlo

No necesitas cuenta de AWS. En Linux, con Python 3.10 o posterior:

```bash
git clone https://github.com/griffin-it-consulting/aws-container-platform.git
cd aws-container-platform
bash scripts/install.sh
.venv/bin/python -m container_platform validate
```

[Pasos para Windows](docs/DETALLES.es.md#pruébala)

## Tres decisiones

**Imagen por digest, no por etiqueta.** Una etiqueta puede apuntar mañana a otra imagen. El digest identifica siempre el mismo contenido, y Terraform rechaza cualquier otra forma.

**Contenedores sin dirección pública.** Solo el balanceador recibe tráfico. Los servicios de AWS se alcanzan por endpoints privados, y NAT es opcional porque tiene costo fijo.

**Un plan que borra o reemplaza no se aplica.** La herramienta revisa el plan guardado y exige aprobar su hash exacto. Así, lo que se aplica es lo que se revisó.

## Alcance y próximos pasos

El siguiente paso ya está preparado y probado sin AWS: configuración de [HTTPS y autoescalado](examples/https-autoscaling/platform.yaml), y un [generador de carga](scripts/load_test.py) que mide errores y latencia mientras cambian las tareas. En local, esa prueba encontró que la API de ejemplo rechazaba conexiones con diez clientes. Está corregido.

1. Desplegar con un certificado real y ejecutar la [prueba de carga](docs/HTTPS-Y-CARGA.es.md).
2. Quitar una tarea y medir cuánto tarda ECS en reemplazarla.
3. Entrar a AWS desde GitHub sin claves permanentes.

Checkov deja [6 hallazgos explicados](VALIDATION.md#remaining-checkov-findings). No hay medidas de rendimiento ni de costo en AWS.

[Detalle técnico](docs/DETALLES.es.md) · [Decisiones de diseño](ARCHITECTURE-DECISIONS.md) · [Despliegue](docs/DEPLOYMENT.md) · [Operación](docs/OPERATIONS.md)

Código visible [solo para evaluación](LICENSE). No es una licencia de código abierto.

---

<a name="credenciales"></a>
<p align="center"><strong>Emanuel G. Michea</strong> &nbsp;·&nbsp; Ingeniero de nube</p>

<p align="center">
  <a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543" title="AWS Certified Developer – Associate"><img src="assets/credentials/aws-developer-associate.png" width="46" align="middle" alt="AWS Certified Developer – Associate"></a>
  &nbsp;&nbsp;
  <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce" title="CompTIA Security+ ce"><img src="assets/credentials/comptia-security-plus.png" width="51" align="middle" alt="CompTIA Security+ ce"></a>
  &nbsp;&nbsp;
  <a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6" title="AMD ROCm Certified Associate"><img src="assets/credentials/amd-rocm-associate.png" width="44" align="middle" alt="AMD ROCm Certified Associate"></a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/emanuel-g-michea-b6b202449/" title="LinkedIn"><img src="assets/credentials/linkedin.svg" width="20" align="absmiddle" alt="">&nbsp;LinkedIn</a>
  &nbsp;&nbsp;&nbsp;
  <a href="mailto:emanuelgm1998@gmail.com" title="Correo"><img src="assets/credentials/email.svg" width="20" align="absmiddle" alt="">&nbsp;Correo</a>
</p>
