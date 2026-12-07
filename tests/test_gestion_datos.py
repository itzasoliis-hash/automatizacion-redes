import json
import tempfile
import unittest
from pathlib import Path
from src.gestion_datos import (
    cargar_dispositivos,
    buscar_dispositivo,
    validar_dispositivo,
)


class TestGestionDatos(unittest.TestCase):
    def setUp(self):
        """Prepara datos de prueba para cada caso."""
        self.dispositivos = [
            {
                "id": 1,
                "nombre": "Router-R1",
                "tipo": "Router",
                "ip": "192.168.6.70",
                "estado": "Activo",
            },
            {
                "id": 2,
                "nombre": "Switch-S1",
                "tipo": "Switch",
                "ip": "10.1.1.3",
                "estado": "Activo",
            },
        ]

    # --- 5 Pruebas base ---
    def test_buscar_dispositivo_existente(self):
        resultado = buscar_dispositivo(self.dispositivos, 1)
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado["nombre"], "Router-R1")

    def test_buscar_dispositivo_inexistente(self):
        resultado = buscar_dispositivo(self.dispositivos, 99)
        self.assertIsNone(resultado)

    def test_validar_dispositivo_correcto(self):
        dispositivo = {
            "nombre": "Router-R3",
            "tipo": "Router",
            "ip": "192.168.1.3",
            "estado": "Activo",
        }
        self.assertTrue(validar_dispositivo(dispositivo))

    def test_validar_dispositivo_incompleto(self):
        dispositivo = {
            "nombre": "Router-R3",
            "tipo": "Router",
            "ip": "192.168.1.3",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_cargar_dispositivos(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "datos.json"
            with ruta.open("w", encoding="utf-8") as archivo:
                json.dump(self.dispositivos, archivo)
            resultado = cargar_dispositivos(ruta)
            self.assertEqual(len(resultado), 2)
            self.assertEqual(resultado[0]["nombre"], "Router-R1")

    # --- 4 Pruebas adicionales (Parte 6) ---
    def test_validar_nombre_vacio(self):
        dispositivo = {
            "nombre": "   ",
            "tipo": "Router",
            "ip": "192.168.1.4",
            "estado": "Activo",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_ip_vacia(self):
        dispositivo = {
            "nombre": "Router-R4",
            "tipo": "Router",
            "ip": "",
            "estado": "Activo",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_campo_tipo_incorrecto(self):
        dispositivo = {
            "nombre": "Router-R5",
            "tipo": "Router",
            "ip": 19216815,  # Entero en lugar de str
            "estado": "Activo",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_estado_nulo(self):
        dispositivo = {
            "nombre": "Switch-S2",
            "tipo": "Switch",
            "ip": "10.1.1.4",
            "estado": None,
        }
        self.assertFalse(validar_dispositivo(dispositivo))


if __name__ == "__main__":
    unittest.main()