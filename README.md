# 🐾 Programación Orientada a Objetos en Python (POO)

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Contributions Welcome](https://img.shields.io/badge/Contributions-Welcome-brightgreen.svg)](CONTRIBUTING.md)

Un proyecto educativo que demuestra los conceptos fundamentales de la **Programación Orientada a Objetos (POO)** en Python mediante una jerarquía de clases que representan seres vivos, mamíferos y personas.

## 📋 Tabla de Contenidos

- [🌟 Características](#-características)
- [🏗️ Arquitectura del Proyecto](#️-arquitectura-del-proyecto)
- [📦 Instalación](#-instalación)
- [🚀 Uso](#-uso)
- [📚 Clases y Jerarquía](#-clases-y-jerarquía)
- [🔧 Métodos y Atributos](#-métodos-y-atributos)
- [🤝 Contribuciones](#-contribuciones)
- [📄 Licencia](#-licencia)

## 🌟 Características

✨ **Herencia**: Implementación de herencia múltiple niveles  
🔄 **Polimorfismo**: Sobrescritura de métodos en subclases  
📊 **Encapsulación**: Atributos y métodos organizados en clases  
🎯 **Demostración Práctica**: Ejemplos concretos de POO en acción  
📖 **Código Educativo**: Comentarios detallados para aprendizaje  

## 🏗️ Arquitectura del Proyecto

```
POP_python/
├── main.py                 # Punto de entrada y demostración
├── README.md              # Este archivo
├── seres_vivos/
│   ├── __init__.py
│   ├── ser_vivo.py        # Clase base SerVivo
│   └── __pycache__/
├── mamiferos/
│   ├── __init__.py
│   ├── mamifero.py        # Clase Mamifero (hereda de SerVivo)
│   └── __pycache__/
└── personas/
    ├── __init__.py
    ├── personas.py        # Clase Personas (hereda de Mamifero)
    └── __pycache__/
```

## 📦 Instalación

### Prerrequisitos

- **Python 3.8 o superior**
- No se requieren dependencias externas

### Pasos de Instalación

1. **Clona el repositorio** (si aplica):
   ```bash
   git clone https://github.com/tu-usuario/pop-python.git
   cd pop-python
   ```

2. **Ejecuta el programa**:
   ```bash
   python main.py
   ```

## 🚀 Uso

### Ejecución Básica

Ejecuta el archivo principal para ver la demostración:

```bash
python main.py
```

### Salida Esperada

```
Demostrando Programación Orientada a Objetos (POO)
###SER VIVO###
Nombre: apamate
Edad: 40 años
Especie: arbol
Hábitat: terrestre
Vivo: Sí

###PERSONA###
Nombre: Juan
Edad: 25 años
Especie: humano
Hábitat: terrestre
Tipo de pelo: piel
Meses de gestación: 9
Idioma: Español
Ocupación: Ingeniero

###MAMÍFERO###
Nombre: León
Edad: 10 años
Especie: perro
Hábitat: domestico
Tipo de pelo: labrador
Meses de gestación: 3
```

## 📚 Clases y Jerarquía

### 🏛️ Jerarquía de Herencia

```
SerVivo (Clase Base)
├── nombre
├── edad
├── especie
├── habitad
├── vivo
└── métodos: alimentarse(), respirar(), mostrar_informacion()

    └── Mamifero (Hereda de SerVivo)
        ├── tipo_pelo
        ├── gestacion_meses
        ├── amamanta
        └── métodos: alimentarse(), parir(), mostrar_informacion()

        └── Personas (Hereda de Mamifero)
            ├── idioma
            ├── ocupacion
            └── métodos: alimentarse(), comunicarse(), trabajar(), mostrar_informacion()
```

### 📖 Descripción de Clases

| Clase | Descripción | Atributos Específicos |
|-------|-------------|----------------------|
| **SerVivo** | Clase base que representa cualquier ser vivo | `nombre`, `edad`, `especie`, `habitad`, `vivo` |
| **Mamifero** | Mamíferos que heredan características de seres vivos | `tipo_pelo`, `gestacion_meses`, `amamanta` |
| **Personas** | Humanos que heredan de mamíferos | `idioma`, `ocupacion` |

## 🔧 Métodos y Atributos

### SerVivo
- **`__init__(nombre, edad, especie, habitad)`**: Constructor
- **`alimentarse()`**: Simula alimentación
- **`respirar()`**: Simula respiración
- **`mostrar_informacion()`**: Muestra todos los atributos

### Mamifero
- **Hereda todos los métodos de SerVivo**
- **`parir()`**: Simula el parto
- **`mostrar_informacion()`**: Sobrescribe para incluir atributos específicos

### Personas
- **Hereda todos los métodos de Mamifero**
- **`comunicarse()`**: Simula comunicación en idioma específico
- **`trabajar()`**: Simula actividad laboral
- **`mostrar_informacion()`**: Sobrescribe para incluir atributos específicos

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! 🎉

### Cómo Contribuir

1. **Fork** el proyecto
2. **Crea** una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. **Commit** tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. **Push** a la rama (`git push origin feature/AmazingFeature`)
5. **Abre** un Pull Request

### Ideas para Contribuciones

- 🐦 Agregar más tipos de mamíferos
- 🌱 Extender la clase SerVivo con más especies
- 🎨 Mejorar la interfaz de usuario
- 📊 Agregar estadísticas y análisis
- 🧪 Crear tests unitarios

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

---

⭐ **Si te gusta este proyecto, dale una estrella!**

Hecho con ❤️ y Python