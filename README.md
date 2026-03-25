# k8s-blue-green-deployment-system

## Overview
A blue/green deployment demo for Kubernetes research. The project focuses on application variant switching and ingress/upstream update concepts.

## Architecture
- Node.js app serves release identity
- Switch script flips active release state
- NGINX upstream file represents traffic cutover logic

## Components
- `app/`
- `scripts/switch.py`
- `nginx/upstream.conf`

## Prerequisites
- Node.js 18+
- Python 3.9+
- Kubernetes/Ingress for real deployment validation

## Local / Dev Notes
```bash
cd app && npm install && RELEASE_COLOR=blue npm start
python3 scripts/switch.py green
```

## Kubernetes Structure
Use separate blue and green Deployments/Services and update ingress or upstream references during promotion.

## Configuration
- `RELEASE_COLOR` controls app response
- `state/active_release.txt` records desired active release in the demo

## Implemented vs Conceptual
Implemented: app, switch helper, example upstream config.
Conceptual: fully automated health-gated promotion and rollback controller.

## Limitations
- No live ingress patching in the MVP
- Single endpoint demo only

## Safety Notes
Always validate green before traffic cutover in real environments.
