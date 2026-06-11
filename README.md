# 🧬 Proyecto Mini Darwin: *C. elegans in silico*

¡Bienvenido al laboratorio virtual! Este repositorio aloja el código fuente del Proyecto Mini Darwin, un intento de vanguardia para recrear la ontogenia (el desarrollo embrionario) de un *Caenorhabditis elegans* *in silico* utilizando Inteligencia Artificial y sistemas multiagente.

Link de Desarrollo: https://raspy-operation-622.notion.site/MINI-DARWIN-37936ac0c9458000b3adc69028a40d80

## 🔬 Descripción General

El *C. elegans* es un organismo eutélico cuyo linaje celular embrionario está 100% mapeado. El proyecto utiliza este determinismo biológico para entrenar redes neuronales que imitan el comportamiento celular. A través de un enfoque híbrido, combinamos motores biofísicos con Aprendizaje por Refuerzo Multiagente (MARL) guiado fuertemente por la matriz de datos del linaje biológico real.

## 🏗️ Arquitectura del Sistema

El simulador está construido sobre tres pilares tecnológicos fundamentales:

* **El Motor Físico y Químico (El Universo):** Utilizamos CompuCell3D (CC3D). Este motor se encargará de la biomecánica (adhesión, volumen) y resolverá las ecuaciones matemáticas de reacción-difusión para los químicos.
* **El Oráculo de Datos (La Verdad Absoluta):** Nos alimentamos del Dataset DevoZoo. Este proveerá los árboles de linaje, las coordenadas espaciales correctas a lo largo del tiempo y los mapas de expresión génica. Para optimizar la lectura espacial en Python, utilizamos la base estructurada `position-time-volume.csv`.
* **El Cerebro (Framework de IA):** Implementamos librerías estándar de RL (como Ray RLlib o PettingZoo) con el algoritmo MAPPO (Multi-Agent Proximal Policy Optimization). 

## 🧠 Ecosistema de Agentes (CTDE)

Para solucionar problemas críticos como el estancamiento y la "no-estacionariedad", utilizamos el paradigma CTDE (Entrenamiento Centralizado, Ejecución Descentralizada) con tres entidades clave:

* **Los Actores (Células Locales):** Tienen cerebros pequeños que solo pueden "oler" la química en su radio inmediato y decidir cómo moverse. Durante la inferencia local, operan de forma completamente descentralizada.
* **El Crítico (El Director de Orquesta):** Una red neuronal gigante y centralizada que solo existe durante el entrenamiento en la nube. Ve todo el tablero 3D y le susurra a las células cómo corregir sus errores, dándole sentido matemático al caos colectivo.
* **El Guía Optogenético (El Farero):** Un agente manipulador del entorno cuya función es inyectar morfógenos virtuales temporales para "desatascar" a las células que se pierdan. Aplica un Aprendizaje Curricular (Curriculum Learning) que se irá desvaneciendo con el tiempo para evitar la sobredependencia.

## 🚀 Fases de Desarrollo

* **Fase 1: Aprender a Escuchar (Producto Mínimo Viable)**
  * **Secreción Química Rígida:** Escrita en código Python estándar en Steppables, las células secretan según el reloj biológico exacto del dataset DevoZoo.
  * **Movimiento Autónomo:** Las redes neuronales aprenden a leer los gradientes químicos y moverse para armar el gusano.
* **Fase 2: Aprender a Hablar (La Evolución Abierta)**
  * Se elimina el código rígido de secreción.
  * Usando la anatomía neuronal aprendida, se introducen Algoritmos Genéticos (Neuroevolución). El objetivo es dejar que las células muten y aprendan a secretar sus propios químicos para auto-organizarse.

## ⚖️ Sistema de Justicia (Bucle de Recompensa)

* **Recompensa Densa Temporal:** En cada paso, el entorno compara la posición de cada célula con el dataset de DevoZoo, otorgando fracciones de puntos (+0.1) por estar en el vector correcto.
* **Pérdida Global (Comunismo Celular):** La recompensa final se condiciona por la "forma global" del embrión. Si una célula es perfecta pero el embrión es deforme, todas pierden puntos, haciendo obligatoria la cooperación.