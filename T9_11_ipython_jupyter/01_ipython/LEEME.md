Para probar interactive Python es necesario instalar el paqeute ipython y ejecutar el prompt interactivo:

PS X> **uv venv .venv --python 3.14**

PS X> **.\.venv\Scripts\activate.ps1**

(.venv) PS X> **uv pip install ipython matplotlib**

(.venv) PS X> **ipython**

Probar la siguiente secuencia de ejecución de sentancias y expresiones:

In [-]:  **notas = [ 7, 7.5, 8, 8.5, 9, 9.5, 10 ]**
In [-]:  **notas?**

Type:        list
String form: [7, 7.5, 8, 8.5, 9, 9.5, 10]
Length:      7
Docstring:
Built-in mutable sequence.

If no argument is given, the constructor creates a new empty list.
The argument must be an iterable if specified.

In [-]:  **media = sum(notas) / len(notas)**

In [-]:  **media**
Out[-]: 8.5

Ahora se introducen todas las líneas de una vez en el siguiente prompt

In [-]:  import matplotlib.pyplot as plt
plt.bar(range(1,len(notas)+1), notas)
plt.axhline(5, linestyle="--")
plt.ylabel("Nota")
plt.title("Notas de alumnos")
plt.show()

¿Qué se obtiene?

Este ejemplo se puede ejecutar también desde Visual Studio Code usando la opción "Python: Start terminal REPL".