from fastapi import HTTPException, status

from models.cirugia import Cirugia


class ActualizarCirugiaController:

    def __init__(self, cirugia_repo):
        self.cirugia_repo = cirugia_repo

    def actualizar(self, id, data):

        cirugia = self.cirugia_repo.get_by_id(id)

        if cirugia is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cirugía no encontrada."
            )

        nueva = Cirugia(

            id=id,

            paciente_id=data.paciente_id,

            tipo_cirugia_id=data.tipo_cirugia_id,

            quirofano_id=data.quirofano_id,

            fecha_programada=data.fecha_programada,

            fecha_inicio=data.fecha_inicio,

            fecha_fin=data.fecha_fin,

            estado=data.estado,

            prioridad=data.prioridad,

            creado_por=data.creado_por,

            observaciones=data.observaciones
        )

        self.cirugia_repo.update(nueva)

        return nueva