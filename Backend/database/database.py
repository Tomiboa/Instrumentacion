import sqlite3


class Database:

    def __init__(self, db_name="cirugias.db"):

        self.conn = sqlite3.connect(
            db_name,
            check_same_thread=False
        )

        self.conn.execute("PRAGMA foreign_keys = ON")

        self.cursor = self.conn.cursor()

        self.create_table()

    def create_table(self):

        # ============================
        # PACIENTES
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS pacientes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dni TEXT UNIQUE,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            fecha_nacimiento TEXT,
            sexo TEXT,
            grupo_sanguineo TEXT,
            factor_rh TEXT,
            alergias TEXT,
            obra_social TEXT,
            observaciones TEXT
        )
        """)

        # ============================
        # QUIROFANOS
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS quirofanos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            estado TEXT
        )
        """)

        # ============================
        # TIPOS DE CIRUGIA
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tipos_cirugia(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            tiempo_estimado INTEGER,
            requiere_sangre INTEGER,
            unidades_recomendadas INTEGER
        )
        """)

        # ============================
        # PERSONAL
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS personal(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            matricula TEXT,
            profesion TEXT
        )
        """)

        # ============================
        # CIRUGIAS
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS cirugias(
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            paciente_id INTEGER NOT NULL,
            tipo_cirugia_id INTEGER NOT NULL,
            quirofano_id INTEGER NOT NULL,

            fecha_programada TEXT,
            fecha_inicio TEXT,
            fecha_fin TEXT,

            estado TEXT,
            prioridad TEXT,
            creado_por TEXT,
            observaciones TEXT,

            FOREIGN KEY (paciente_id) REFERENCES pacientes(id),
            FOREIGN KEY (tipo_cirugia_id) REFERENCES tipos_cirugia(id),
            FOREIGN KEY (quirofano_id) REFERENCES quirofanos(id)
        )
        """)

        # ============================
        # PARTICIPANTES
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS participantes_cirugia(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cirugia_id INTEGER,
            personal_id INTEGER,
            rol TEXT,

            FOREIGN KEY (cirugia_id) REFERENCES cirugias(id),
            FOREIGN KEY (personal_id) REFERENCES personal(id)
        )
        """)

        # ============================
        # CHECKLIST PREOPERATORIO
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS checklist_preoperatorio(
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            cirugia_id INTEGER,

            identidad_verificada INTEGER,
            consentimiento_firmado INTEGER,
            sitio_marcado INTEGER,
            ayuno_correcto INTEGER,
            alergias_confirmadas INTEGER,
            estudios_completos INTEGER,
            sangre_confirmada INTEGER,

            observaciones TEXT,

            FOREIGN KEY (cirugia_id) REFERENCES cirugias(id)
        )
        """)

        # ============================
        # BANCO DE SANGRE
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS banco_sangre(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo_sangre TEXT,
            unidades_disponibles INTEGER
        )
        """)

        # ============================
        # RESERVAS DE SANGRE
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS reserva_sangre(
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            cirugia_id INTEGER,
            tipo_sangre TEXT,
            unidades INTEGER,
            estado TEXT,

            FOREIGN KEY (cirugia_id) REFERENCES cirugias(id)
        )
        """)

        # ============================
        # ANESTESIA
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS anestesia(
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            cirugia_id INTEGER,

            tipo_anestesia TEXT,
            hora_inicio TEXT,
            hora_fin TEXT,

            FOREIGN KEY (cirugia_id) REFERENCES cirugias(id)
        )
        """)

        # ============================
        # MEDICAMENTOS
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicamentos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            presentacion TEXT
        )
        """)

        # ============================
        # MEDICAMENTOS ADMINISTRADOS
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicamentos_administrados(
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            anestesia_id INTEGER,
            medicamento_id INTEGER,

            dosis REAL,
            unidad TEXT,
            momento TEXT,

            FOREIGN KEY (anestesia_id) REFERENCES anestesia(id),
            FOREIGN KEY (medicamento_id) REFERENCES medicamentos(id)
        )
        """)

        # ============================
        # INSTRUMENTAL
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS instrumental(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT,
            nombre TEXT,
            esterilizado INTEGER
        )
        """)

        # ============================
        # INSTRUMENTAL UTILIZADO
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS instrumental_utilizado(
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            cirugia_id INTEGER,
            instrumental_id INTEGER,

            cantidad_inicial INTEGER,
            cantidad_final INTEGER,

            FOREIGN KEY (cirugia_id) REFERENCES cirugias(id),
            FOREIGN KEY (instrumental_id) REFERENCES instrumental(id)
        )
        """)

        # ============================
        # MATERIAL DESCARTABLE
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS materiales(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            tipo TEXT
        )
        """)

        # ============================
        # MATERIAL UTILIZADO
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS material_utilizado(
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            cirugia_id INTEGER,
            material_id INTEGER,

            cantidad_inicial INTEGER,
            cantidad_final INTEGER,

            FOREIGN KEY (cirugia_id) REFERENCES cirugias(id),
            FOREIGN KEY (material_id) REFERENCES materiales(id)
        )
        """)

        # ============================
        # CHECKLIST FINAL
        # ============================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS checklist_final(
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            cirugia_id INTEGER,

            recuento_instrumental INTEGER,
            recuento_gasas INTEGER,
            recuento_agujas INTEGER,
            muestras_rotuladas INTEGER,
            autorizado_cierre INTEGER,

            observaciones TEXT,

            FOREIGN KEY (cirugia_id) REFERENCES cirugias(id)
        )
        """)

        self.conn.commit()

    def execute(self, query, params=()):
        self.cursor.execute(query, params)
        self.conn.commit()
        return self.cursor

    def close(self):
        self.conn.close()