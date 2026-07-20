from fastapi import HTTPException, status

from models.cirugia import Cirugia


class CrearCirugiaController:

    def __init__(
        self,
        cirugia_repo,
        paciente_service,
        tipo_cirugia_service,
        quirofano_service,
        banco_sangre_service,
        checklist_service
    ):

        self.cirugia_repo = cirugia_repo
        self.paciente_service = paciente_service
        self.tipo_cirugia_service = tipo_cirugia_service
        self.quirofano_service = quirofano_service
        self.banco_sangre_service = banco_sangre_service
        self.checklist_service = checklist_service

    def crear(self, cirugia_data):

        # ===============================
        # Validar paciente
        # ===============================

        paciente = self.paciente_service.validar_paciente(
            cirugia_data.paciente_id
        )

        # ===============================
        # Validar tipo de cirugía
        # ===============================

        tipo = self.tipo_cirugia_service.validar_tipo(
            cirugia_data.tipo_cirugia_id
        )

        # ===============================
        # Validar quirófano
        # ===============================

        self.quirofano_service.validar_quirofano(
            cirugia_data.quirofano_id
        )

        self.quirofano_service.verificar_disponibilidad(
            cirugia_data.quirofano_id,
            cirugia_data.fecha_programada
        )

        # ===============================
        # Validar sangre
        # ===============================

        if tipo.requiere_sangre:

            tipo_sangre = (
                paciente.grupo_sanguineo +
                paciente.factor_rh
            )

            self.banco_sangre_service.verificar_disponibilidad(
                tipo_sangre,
                tipo.unidades_recomendadas
            )

            self.banco_sangre_service.reservar(
                tipo_sangre,
                tipo.unidades_recomendadas
            )

        # ===============================
        # Crear objeto cirugía
        # ===============================

        cirugia = Cirugia(
            paciente_id=cirugia_data.paciente_id,
            tipo_cirugia_id=cirugia_data.tipo_cirugia_id,
            quirofano_id=cirugia_data.quirofano_id,
            fecha_programada=cirugia_data.fecha_programada,
            fecha_inicio=None,
            fecha_fin=None,
            estado="PROGRAMADA",
            prioridad=cirugia_data.prioridad,
            creado_por=cirugia_data.creado_por,
            observaciones=cirugia_data.observaciones
        )

        # ===============================
        # Guardar cirugía
        # ===============================

        cirugia = self.cirugia_repo.create(cirugia)

        # ===============================
        # Crear checklist automáticamente
        # ===============================

        self.checklist_service.crear_checklist(
            cirugia.id
        )

        return cirugia