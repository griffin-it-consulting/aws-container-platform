# HTTPS, autoescalado y prueba de carga

HTTPS y el autoescalado están escritos en Terraform y probados con un proveedor simulado. La prueba de carga solo se ha ejecutado contra un servidor local. **Nada de esto ha corrido todavía en AWS.** [English version](HTTPS-AND-LOAD-TEST.md)

## Qué necesitas

- Un dominio y un certificado de ACM ya emitido en la misma región.
- Un bucket para los registros del balanceador.
- Permiso del dueño de la cuenta de AWS. El balanceador, las tareas y la red cuestan dinero mientras existan.

## Preparar la configuración

Copia [el ejemplo](../examples/https-autoscaling/platform.yaml) a `config/platform.local.yaml` y reemplaza los valores ficticios. Define:

| Ajuste | Valor | Por qué |
| --- | --- | --- |
| Puerto 443 | TLS 1.2 o 1.3 | `ELBSecurityPolicy-TLS13-1-2-2021-06` |
| Puerto 80 | Redirección 301 | Nunca sirve la aplicación |
| Direcciones permitidas | Solo la tuya | La ruta de prueba no debe ser pública |
| Tareas | Mínimo 2, máximo 6 | Una puede fallar sin detener el servicio |
| Objetivo | 60% de CPU media | Deja margen mientras arrancan tareas nuevas |

Después sigue la [guía de despliegue](DEPLOYMENT.md): `plan`, revisión y `deploy`.

## Subir la carga

La API de ejemplo tiene una ruta `/work` que gasta CPU hasta 200 ms por solicitud. Responde 404 salvo que el servicio tenga `LOAD_TEST=enabled`.

```sh
python scripts/load_test.py "https://api.example.com/work?ms=100" \
  --confirm-host api.example.com --workers 20 --seconds 900 \
  --ecs-cluster CLUSTER --ecs-service api
```

El informe muestra solicitudes por segundo, errores, latencia p50, p95 y p99, y cuántas tareas tenía ECS cada 15 segundos. El script solo acepta otro servidor si repites su nombre, y siempre verifica el certificado.

El escalado suele tardar varios minutos: una alarma de CloudWatch debe ver primero la CPU por encima del objetivo. Quince minutos es un punto de partida, no un valor medido.

## Aceptar o rechazar

- [ ] `curl -I http://DOMINIO` devuelve 301 y `https://` devuelve 200 con un certificado válido.
- [ ] `openssl s_client -tls1_1 -connect DOMINIO:443` falla.
- [ ] Las tareas suben de 2 con carga y nunca pasan de 6.
- [ ] Los errores no superan el 1% mientras se agregan tareas.
- [ ] Las tareas vuelven a 2 cuando termina la carga.
- [ ] Se quita `LOAD_TEST` y se borran los recursos.

Guarda el informe JSON y los eventos de ECS como evidencia.
