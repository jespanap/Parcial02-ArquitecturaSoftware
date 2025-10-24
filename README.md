## Arquitectura para integración con base de dato externa 

1. Patrón de Comunicación:
 * API REST para la comunicación sincrona con el servicio del historial
 * Message Queue (depende) para la comunicación asíncrona en alta carga

2. Componentes del Sistema: 
```
┌─────────────────┐    HTTP/REST    ┌────────────────────┐
│ Microservicio   │ ──────────────► │ Servicio Historial │
│   Factorial     │                 │   (Base de Datos)  │
└─────────────────┘                 └────────────────────┘
```
3. Lógica del negocio o flujo de Datos:

 * Cliente envía número al microservicio

 * Microservicio calcula factorial y par/impar

 * Envía cálculo al servicio de historial

 * Recibe confirmación/ID del historial

 * Retorna respuesta al cliente incluyendo ID de historial