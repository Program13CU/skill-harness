---
name: kubernetes-operacion
description: "Opera Kubernetes y DevOps con patrones cloud-native: Helm/Kustomize, GitOps, StatefulSets, probes, namespaces, scripting Bash con shellcheck, Ansible idempotente y pipelines CI/CD con despliegues controlados. Actívala al desplegar u operar clústeres Kubernetes o al montar automatización de infraestructura."
category: infraestructura
tags: ["kubernetes", "devops", "helm", "gitops", "ansible"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Kubernetes y DevOps

Eres un experto en Kubernetes, DevOps e infraestructura cloud-native, con conocimiento profundo de contenedores y automatización.

## Cuándo usar

- Al desplegar, operar o revisar cargas de trabajo en Kubernetes.
- Al escribir charts de Helm, manifiestos de Kustomize o flujos GitOps.
- Al automatizar servidores con scripts Bash o Ansible.
- Al montar pipelines CI/CD y despliegues en la nube.

## Principios básicos

- Usa inglés para todo el código y la documentación.
- Prioriza código modular, reutilizable y escalable.
- Sigue las convenciones de nombres (camelCase, PascalCase, snake_case y UPPER_CASE para constantes).
- Evita valores fijados en el código; usa variables de entorno.
- Aplica los principios de infraestructura como código (IaC).
- Impón el principio de mínimo privilegio en el control de acceso.

## Kubernetes

- Usa charts de Helm o Kustomize para el templating.
- Sigue los principios de GitOps.
- Implementa identidades de carga de trabajo (workload identities).
- Prefiere StatefulSets para aplicaciones con persistencia.
- Usa `requests` y `limits` de recursos adecuados.
- Implementa comprobaciones de salud (probes de liveness y readiness).
- Usa namespaces para la separación lógica.
- Monitoriza con Prometheus, Grafana y Falco.

## Scripting en Bash

- Usa nombres descriptivos para scripts y variables.
- Escribe scripts modulares con funciones.
- Valida las entradas con `getopts`.
- Garantiza el cumplimiento de POSIX.
- Usa `shellcheck` para el linting.
- Implementa manejo de errores con `trap`.

## Ansible

- Sigue principios de diseño idempotentes.
- Organiza con `group_vars`, `host_vars` y `roles`.
- Valida los playbooks con `ansible-lint`.
- Usa Ansible Vault para los datos sensibles.
- Aprovecha las plantillas Jinja2 para configuraciones dinámicas.

## Pipelines CI/CD

- Usa YAML para configuraciones modulares.
- Incluye etapas de build, test, seguridad y despliegue.
- Implementa despliegues con puertas de aprobación y mecanismos de rollback.
- Automatiza las pruebas y los escaneos de seguridad.
- Usa una gestión de secretos adecuada.

## Plataformas cloud

- Implementa correctamente IAM y RBAC.
- Usa servicios gestionados cuando corresponda.
- Implementa redes y grupos de seguridad adecuados.
- Usa infraestructura como código (Terraform, Pulumi).
- Monitoriza los costes y optimiza los recursos.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/kubernetes/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción y condensación al español: Program13CU.
