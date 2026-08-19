# 📤 Subir el proyecto a GitHub

## 1. Crear el repositorio

En GitHub, crear un repositorio nuevo.

Nombre sugerido:

`investigador-archivos-python`

## 2. Abrir la terminal en esta carpeta

```bash
cd ruta/al/proyecto_archivos_clase13
```

## 3. Inicializar Git

```bash
git init
```

## 4. Agregar los archivos

```bash
git add .
```

## 5. Crear el primer commit

```bash
git commit -m "Proyecto base clase 13"
```

## 6. Conectar el repositorio remoto

Copiar desde GitHub la URL del repositorio y ejecutar el comando que GitHub proporciona, por ejemplo:

```bash
git remote add origin URL_DEL_REPOSITORIO
```

## 7. Subir el proyecto

```bash
git branch -M main
git push -u origin main
```

## 8. Verificar

Abrir el repositorio en GitHub y comprobar que aparecen:

- `main.py`
- `README.md`
- `.gitignore`
- `datos/`
