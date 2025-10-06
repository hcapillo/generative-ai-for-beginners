import subprocess
import sys  # Agregado para usar sys.stderr y sys.exit

def listdir(dir):
    cmd = 'ls -l ' + dir
    print("Command to run:", cmd)  # Corregido el mensaje

    (status, output) = subprocess.getstatusoutput(cmd)

    if status:  # Si hay error (status != 0)
        print(f"Error al ejecutar el comando. Código de salida: {status}")
        sys.stderr.write(output)
        sys.exit(status)
    else:  # Si no hay error (status == 0)
        print("Comando ejecutado exitosamente. Aquí está la salida:")
        print(output)  # Nueva línea: muestra la lista de archivos

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        dir = sys.argv[1]  # Toma el primer argumento como directorio
    else:
        dir = '.'  # Usa el directorio actual si no se proporciona argumento
    listdir(dir)