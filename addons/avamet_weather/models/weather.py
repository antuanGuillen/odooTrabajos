import base64
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

import json
from pathlib import Path

from odoo import models, fields
from odoo.exceptions import UserError


class AvametWeather(models.Model):
    _name = 'avamet.weather'
    _description = 'Registro meteorológico AVAMET'
    _order = 'live_updated desc, id desc'

    # ==================================================
    # IDENTIFICACIÓN
    # ==================================================

    name = fields.Char(
        string='Referencia',
        required=True,
        default='Nuevo registro'
    )

    external_id = fields.Char(
        string='ID de Elasticsearch',
        index=True,
        copy=False
    )

    # ==================================================
    # FOTOGRAFÍAS
    # ==================================================

    webcam1_file = fields.Char(string='Archivo cámara 1')
    webcam2_file = fields.Char(string='Archivo cámara 2')

    webcam1_image = fields.Image(
    string='Fotografía cámara 1',
    max_width=1280,
    max_height=1280,
    )

    webcam2_image = fields.Image(
        string='Fotografía cámara 2',
        max_width=1280,
        max_height=1280,
    )

    # ==================================================
    # FECHA Y SERIES TEMPORALES
    # ==================================================

    live_updated = fields.Datetime(
        string='Fecha de actualización',
        required=True
    )

    series_start_utc = fields.Datetime(
        string='Inicio de la serie'
    )

    series_end_utc = fields.Datetime(
        string='Final de la serie'
    )

    # ==================================================
    # DATOS METEOROLÓGICOS ACTUALES
    # ==================================================

    live_temp = fields.Float(string='Temperatura (°C)')
    live_temp_min = fields.Float(string='Temperatura mínima (°C)')
    live_temp_max = fields.Float(string='Temperatura máxima (°C)')
    live_humidity = fields.Float(string='Humedad (%)')
    live_pressure = fields.Float(string='Presión (hPa)')
    live_wind_kmh = fields.Float(string='Viento (km/h)')
    live_wind_dir = fields.Char(string='Dirección del viento')
    live_gust_kmh = fields.Float(string='Racha máxima (km/h)')
    live_rain_mm = fields.Float(string='Lluvia acumulada (mm)')
    live_rain_1h_mm = fields.Float(string='Lluvia última hora (mm)')

    # ==================================================
    # ESTADÍSTICAS DE TEMPERATURA: 7 DÍAS
    # ==================================================

    temp_points_7d = fields.Integer(string='Puntos temperatura 7 días')
    temp_last_7d = fields.Float(string='Última temperatura 7 días')
    temp_min_7d = fields.Float(string='Temperatura mínima 7 días')
    temp_max_7d = fields.Float(string='Temperatura máxima 7 días')
    temp_mean_7d = fields.Float(string='Temperatura media 7 días')

    # ==================================================
    # ESTADÍSTICAS DE HUMEDAD: 7 DÍAS
    # ==================================================

    humidity_points_7d = fields.Integer(string='Puntos humedad 7 días')
    humidity_last_7d = fields.Float(string='Última humedad 7 días')
    humidity_min_7d = fields.Float(string='Humedad mínima 7 días')
    humidity_max_7d = fields.Float(string='Humedad máxima 7 días')
    humidity_mean_7d = fields.Float(string='Humedad media 7 días')

    # ==================================================
    # ESTADÍSTICAS DE VIENTO: 7 DÍAS
    # ==================================================

    wind_points_7d = fields.Integer(string='Puntos viento 7 días')
    wind_last_7d = fields.Float(string='Último viento 7 días')
    wind_min_7d = fields.Float(string='Viento mínimo 7 días')
    wind_max_7d = fields.Float(string='Viento máximo 7 días')
    wind_mean_7d = fields.Float(string='Viento medio 7 días')

    # ==================================================
    # ESTADÍSTICAS DE PRESIÓN: 7 DÍAS
    # ==================================================

    pressure_points_7d = fields.Integer(string='Puntos presión 7 días')
    pressure_last_7d = fields.Float(string='Última presión 7 días')
    pressure_min_7d = fields.Float(string='Presión mínima 7 días')
    pressure_max_7d = fields.Float(string='Presión máxima 7 días')
    pressure_mean_7d = fields.Float(string='Presión media 7 días')

    last_wind_dir_deg = fields.Float(
        string='Última dirección del viento (°)'
    )

    last_rain_cumulative_mm = fields.Float(
        string='Última lluvia acumulada (mm)'
    )

    pressure_change_3h = fields.Float(
        string='Cambio de presión en 3 horas'
    )

    # ==================================================
    # ESTADÍSTICAS MENSUALES
    # ==================================================

    month = fields.Char(string='Mes')
    month_days = fields.Integer(string='Días del mes')

    month_temp_min = fields.Float(string='Temperatura mínima mensual')
    month_temp_mean = fields.Float(string='Temperatura media mensual')
    month_temp_max = fields.Float(string='Temperatura máxima mensual')

    month_humidity_mean = fields.Float(string='Humedad media mensual')
    month_pressure_mean = fields.Float(string='Presión media mensual')
    month_wind_mean = fields.Float(string='Viento medio mensual')
    month_gust_max = fields.Float(string='Racha máxima mensual')
    month_rain_total = fields.Float(string='Lluvia total mensual')
    month_rainy_days = fields.Integer(string='Días de lluvia mensual')

    # ==================================================
    # ESTADÍSTICAS DIARIAS
    # ==================================================

    day = fields.Char(string='Día')

    day_temp_min = fields.Float(string='Temperatura mínima diaria')
    day_temp_mean = fields.Float(string='Temperatura media diaria')
    day_temp_max = fields.Float(string='Temperatura máxima diaria')

    day_hum_min = fields.Float(string='Humedad mínima diaria')
    day_hum_mean = fields.Float(string='Humedad media diaria')
    day_hum_max = fields.Float(string='Humedad máxima diaria')

    day_pres_min = fields.Float(string='Presión mínima diaria')
    day_pres_mean = fields.Float(string='Presión media diaria')
    day_pres_max = fields.Float(string='Presión máxima diaria')

    day_wind_dir = fields.Char(string='Dirección diaria del viento')
    day_wind_mean = fields.Float(string='Viento medio diario')
    day_gust_max = fields.Float(string='Racha máxima diaria')
    day_rain_mm = fields.Float(string='Lluvia diaria')

    day_index_n = fields.Float(string='Índice diario N')
    day_index_p0 = fields.Float(string='Índice diario P0')

    # ==================================================
    # PREVISIÓN METEOROLÓGICA: 2 DÍAS
    # ==================================================

    forecast_2d_date = fields.Date(string='Fecha de previsión')

    forecast_2d_temp_min_c = fields.Float(
        string='Previsión temperatura mínima (°C)'
    )

    forecast_2d_temp_mean_c = fields.Float(
        string='Previsión temperatura media (°C)'
    )

    forecast_2d_temp_max_c = fields.Float(
        string='Previsión temperatura máxima (°C)'
    )

    forecast_2d_precip_mm = fields.Float(
        string='Previsión de precipitación (mm)'
    )

    forecast_2d_humidity_mean_pct = fields.Float(
        string='Previsión humedad media (%)'
    )

    forecast_2d_wind_mean_kmh = fields.Float(
        string='Previsión viento medio (km/h)'
    )

    forecast_2d_gust_max_kmh = fields.Float(
        string='Previsión racha máxima (km/h)'
    )

    forecast_2d_pressure_mean_hpa = fields.Float(
        string='Previsión presión media (hPa)'
    )

    forecast_2d_cloud_mean_pct = fields.Float(
        string='Previsión nubosidad media (%)'
    )

    # ==================================================
    # RESTRICCIONES
    # ==================================================

    _external_id_unique = models.Constraint(
        'UNIQUE(external_id)',
        'Este registro de AVAMET ya ha sido importado.'
    )

    # ==================================================
    # IMPORTACIÓN JSON
    # ==================================================


    def action_load_webcam_images(self):
        """Descarga y guarda las fotografías de las cámaras AVAMET."""

        self.ensure_one()

        cameras = [
            ('webcam1_file', 'webcam1_image', 'Cámara 1'),
            ('webcam2_file', 'webcam2_image', 'Cámara 2'),
        ]

        values = {}
        errors = []
        downloaded = 0

        for filename_field, image_field, camera_name in cameras:

            filename = self[filename_field]

            if not filename:
                errors.append(f'{camera_name}: no hay archivo asociado.')
                continue

            if self[image_field]:
                continue

            # Evitar rutas ajenas al directorio de fotografías.
            filename = filename.replace('\\', '/').split('/')[-1]

            if (
                filename in ('', '.', '..')
                or not filename.lower().endswith(('.jpg', '.jpeg'))
            ):
                errors.append(f'{camera_name}: nombre de archivo no válido.')
                continue

            url = (
                'http://10.100.22.106/historic/'
                + quote(filename, safe='')
            )

            try:
                request = Request(
                    url,
                    headers={'User-Agent': 'Odoo-AVAMET/1.0'}
                )

                with urlopen(request, timeout=15) as response:
                    image_data = response.read(10 * 1024 * 1024 + 1)

                if len(image_data) > 10 * 1024 * 1024:
                    errors.append(f'{camera_name}: imagen demasiado grande.')
                    continue

                # Comprobar que la respuesta sea realmente una imagen JPEG.
                if not image_data.startswith(b'\xff\xd8\xff'):
                    errors.append(f'{camera_name}: el archivo no es un JPEG válido.')
                    continue

                values[image_field] = base64.b64encode(image_data)
                downloaded += 1

            except (HTTPError, URLError, TimeoutError, OSError) as error:
                errors.append(f'{camera_name}: {error}')

        if values:
            self.write(values)

        if downloaded:
            message = f'Fotografías descargadas: {downloaded}.'
            notification_type = 'success'
        else:
            message = 'No se ha descargado ninguna fotografía.'
            notification_type = 'warning'

        if errors:
            message += ' ' + ' '.join(errors)

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Fotografías AVAMET',
                'message': message,
                'type': notification_type,
                'sticky': bool(errors),
            },
        }
    #mporte del json

    def action_import_demo_json(self, *args, **kwargs):
        """Importa los registros meteorológicos del JSON de demostración."""

        module_path = Path(__file__).resolve().parents[1]
        json_path = module_path / 'demo' / '_search.json'

        if not json_path.exists():
            raise UserError(
                'No se encuentra el archivo demo/_search.json.'
            )

        # Leer archivo JSON
        try:
            with json_path.open('r', encoding='utf-8') as file:
                data = json.load(file)

        except (OSError, json.JSONDecodeError) as error:
            raise UserError(
                f'No se ha podido leer el archivo JSON: {error}'
            )

        # Extraer registros
        hits = data.get('hits', {}).get('hits', [])

        if not hits:
            raise UserError(
                'El archivo JSON no contiene registros meteorológicos.'
            )

        # Obtener identificadores externos
        external_ids = [
            hit.get('_id')
            for hit in hits
            if hit.get('_id')
        ]

        # Buscar identificadores ya existentes en Odoo
        existing_ids = set(
            self.search([
                ('external_id', 'in', external_ids)
            ]).mapped('external_id')
        )

        records_to_create = []

        # Procesar cada registro
        for hit in hits:

            external_id = hit.get('_id')
            source = hit.get('_source', {})

            # Evitar registros duplicados
            if not external_id or external_id in existing_ids:
                continue

            # Preparar campos reconocidos por el modelo
            values = {
                key: value
                for key, value in source.items()
                if key in self._fields
                and key not in ('id', 'external_id', 'name')
                and value is not None
            }

            # Adaptar fechas al formato de Odoo
            for field_name, field in self._fields.items():

                if field_name not in values:
                    continue

                date_value = values[field_name]

                if field.type == 'datetime' and isinstance(date_value, str):
                    values[field_name] = (
                        date_value.replace('T', ' ').replace('Z', '')[:19]
                    )

                elif field.type == 'date' and isinstance(date_value, str):
                    values[field_name] = date_value[:10]

            # Asignar identificador y referencia
            values['external_id'] = external_id

            values['name'] = (
                f"AVAMET {source.get('live_updated', external_id)}"
            )

            records_to_create.append(values)

            # Registrar ID para evitar duplicados en la ejecución
            existing_ids.add(external_id)

        # Crear registros en lotes de 250
        created = 0
        batch_size = 250

        for position in range(0, len(records_to_create), batch_size):

            batch = records_to_create[
                position:position + batch_size
            ]

            self.create(batch)
            created += len(batch)

        # Calcular registros omitidos
        skipped = len(hits) - created

        # Notificar resultado
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Importación AVAMET',
                'message': (
                    f'Registros creados: {created}. '
                    f'Registros omitidos: {skipped}.'
                ),
                'type': 'success',
                'sticky': False,
            },
        }
