# AWS Container Platform — piloto propuesto

[English](COMMERCIAL-BRIEF.md) · [Ver la demostración](README.es.md) · [Comparar las demostraciones AWS](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.es.md)

Para equipos que ya tienen una aplicación en un contenedor y quieren llevarla a AWS.

## Qué decides con el piloto

**¿Está lista esta aplicación para ejecutarse en AWS, y cuánta capacidad reservará?**

1. Elegimos un servicio y una imagen.
2. Acordamos cómo se comprueba su salud, qué recibe, a qué se conecta y si guarda datos.
3. Calculamos la CPU y la memoria en operación normal y en el límite.
4. Revisamos la configuración de Terraform y anotamos los riesgos.

## Qué recibes

| Entregable | Está completo cuando |
| --- | --- |
| Cálculo de capacidad | Muestra mínimo, normal y máximo del servicio, con sus supuestos |
| Lista de riesgos | Cada punto tiene una gravedad y una propuesta |
| Configuración propuesta | Pasa las validaciones sin conectarse a AWS y tiene responsables asignados |

Son entregables propuestos. El alcance final, el precio y los plazos se acuerdan por escrito antes de empezar.

## Qué necesito de ti

- La imagen y la forma de comprobar su salud.
- El tráfico que esperas y si la aplicación guarda datos.
- La red que ya tienes en AWS, si existe.

No envíes contraseñas, claves de acceso ni datos de clientes. Tú conservas el control de tus cuentas y autorizas cada cambio.

## Qué está probado y qué no

El cálculo de capacidad funciona en local. En GitHub Actions pasan 14 pruebas de Python y HTTP, seis pruebas de Terraform simuladas y el arranque y la parada del contenedor de muestra. La red y el servicio de muestra se desplegaron una vez en una cuenta de AWS del autor, se probaron por HTTP y se eliminaron el mismo día. Checkov mantiene [seis hallazgos documentados](VALIDATION.md#remaining-checkov-findings). [Registro de validación](VALIDATION.md)

## Qué queda fuera

El desarrollo de tu aplicación, la migración de datos y las pruebas de carga. El despliegue en tu cuenta se acuerda aparte, con pruebas de escalamiento y de vuelta atrás.

El piloto no garantiza ahorros ni el cumplimiento de una norma, y no incluye soporte continuo ni un acuerdo de nivel de servicio (SLA). Los cargos de AWS y de otros proveedores son del dueño de la cuenta. El uso comercial del código requiere un acuerdo aparte.

## Siguiente paso

[Contacta a Emanuel González Michea](https://www.linkedin.com/in/emanuel-gonzalez-michea/) e indica qué imagen usas, cómo se comprueba su salud, el tráfico que esperas, si guarda datos y qué red ya tienes.
