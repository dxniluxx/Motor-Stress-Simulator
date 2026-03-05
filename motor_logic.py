import time
import random
import datetime

# parámetros del "gemelo digital"
umbral_vibracion = 8.5  # mm/s
umbral_temperatura = 90  # °C


def read_once():
  """Realiza una lectura simulada y devuelve un diccionario con resultados."""
  temp_actual = random.uniform(60, 100)
  vibracion_actual = random.uniform(2, 12)
  alerta = temp_actual > umbral_temperatura or vibracion_actual > umbral_vibracion
  if alerta:
    mensaje = "ALERTA: Fatiga detectada. Reduciendo carga."
  else:
    mensaje = "Normal"
  timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
  return {
    "timestamp": timestamp,
    "temp": temp_actual,
    "vibr": vibracion_actual,
    "alert": alerta,
    "message": mensaje,
  }


if __name__ == "__main__":
  print("Iniciando monitoreo del motor...")
  try:
    while True:
      r = read_once()
      print(f"Temperatura actual: {r['temp']:.2f} °C, Vibración actual: {r['vibr']:.2f} mm/s")
      if r['alert']:
        print("<<< ALERTA: Fatiga dectectada. Posible fallo a mediano plazo.>>>")
        print(">>> Acción: Reduciendo carga de trabajo<<<")
      else:
        print("Estado del motor: Normal.")
      time.sleep(5)
  except KeyboardInterrupt:
    print("Monitoreo detenido.")


