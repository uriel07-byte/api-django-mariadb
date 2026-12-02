# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class BasCanal(models.Model):
    can_id = models.AutoField(primary_key=True, db_comment='Id')
    can_nombre = models.CharField(max_length=255, db_comment='Nombre')
    can_cantidadsuscriptor = models.IntegerField(db_column='can_cantidadSuscriptor', db_comment='CantidadSuscriptor')  # Field name made lowercase.
    can_cantidadmiembro = models.IntegerField(db_column='can_cantidadMiembro', db_comment='CantidadMiembro')  # Field name made lowercase.
    can_cantidadvideopublicado = models.IntegerField(db_column='can_cantidadVideoPublicado', db_comment='CantidadVideoPublicado')  # Field name made lowercase.
    can_cantidadreproduccion = models.IntegerField(db_column='can_cantidadReproduccion', db_comment='CantidadReproduccion')  # Field name made lowercase.
    can_aniocreacion = models.IntegerField(db_column='can_anioCreacion', db_comment='AnioCreacion')  # Field name made lowercase.
    can_identificador = models.CharField(max_length=255, db_comment='Identificador')
    can_vinculo = models.CharField(max_length=255, db_comment='Vinculo')
    can_url = models.CharField(max_length=255, db_comment='Url')
    can_fkpais = models.ForeignKey('BasPais', models.DO_NOTHING, db_column='can_fkpais', db_comment='Pais')
    can_fkpropietario = models.ForeignKey('BasUsuario', models.DO_NOTHING, db_column='can_fkpropietario', db_comment='Propietario')

    class Meta:
        managed = False
        db_table = 'bas_canal'


class BasCategoriaVideo(models.Model):
    catvid_id = models.AutoField(primary_key=True, db_comment='Id')
    catvid_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_categoria_video'


class BasComentario(models.Model):
    com_id = models.AutoField(primary_key=True, db_comment='Id')
    com_cantidadlike = models.IntegerField(db_column='com_cantidadLike', db_comment='CantidadLike')  # Field name made lowercase.
    com_fecha = models.DateField(db_comment='Fecha')
    com_contenido = models.CharField(max_length=255, db_comment='Contenido')
    com_fkusuario = models.ForeignKey('BasUsuario', models.DO_NOTHING, db_column='com_fkusuario', db_comment='Usuario')
    com_fkvideo = models.ForeignKey('BasVideo', models.DO_NOTHING, db_column='com_fkvideo', db_comment='Video')

    class Meta:
        managed = False
        db_table = 'bas_comentario'


class BasEstadoVisibilidadVideo(models.Model):
    estvis_id = models.AutoField(primary_key=True, db_comment='Id')
    estvis_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_estado_visibilidad_video'


class BasListaReproduccion(models.Model):
    lisrep_id = models.AutoField(primary_key=True, db_comment='Id')
    lisrep_nombre = models.CharField(max_length=255, db_comment='Nombre')
    lisrep_fkusuario = models.ForeignKey('BasUsuario', models.DO_NOTHING, db_column='lisrep_fkusuario', db_comment='Usuario')

    class Meta:
        managed = False
        db_table = 'bas_lista_reproduccion'


class BasListaReproduccionVideo(models.Model):
    lisrep_fklistareproduccion = models.ForeignKey(BasListaReproduccion, models.DO_NOTHING, db_column='lisrep_fklistaReproduccion', db_comment='ListaReproduccion')  # Field name made lowercase.
    lisrep_fkvideo = models.ForeignKey('BasVideo', models.DO_NOTHING, db_column='lisrep_fkvideo', db_comment='Video')

    class Meta:
        managed = False
        db_table = 'bas_lista_reproduccion_video'


class BasMiembroCanal(models.Model):
    miecan_id = models.AutoField(primary_key=True, db_comment='Id')
    miecan_fkusuario = models.ForeignKey('BasUsuario', models.DO_NOTHING, db_column='miecan_fkusuario', db_comment='Usuario')
    miecan_fkcanal = models.ForeignKey(BasCanal, models.DO_NOTHING, db_column='miecan_fkcanal', db_comment='Canal')
    miecan_fknivelmembresia = models.ForeignKey('BasNivelMembresia', models.DO_NOTHING, db_column='miecan_fknivelMembresia', db_comment='NivelMembresia')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_miembro_canal'


class BasNivelMembresia(models.Model):
    nivmem_id = models.AutoField(primary_key=True, db_comment='Id')
    nivmem_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_nivel_membresia'


class BasPais(models.Model):
    pai_id = models.AutoField(primary_key=True, db_comment='Id')
    pai_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_pais'


class BasTipoContenido(models.Model):
    tipcon_id = models.AutoField(primary_key=True, db_comment='Id')
    tipcon_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_tipo_contenido'


class BasUsuario(models.Model):
    usu_id = models.AutoField(primary_key=True, db_comment='Id')
    usu_nombre = models.CharField(max_length=255, db_comment='Nombre')
    usu_correo = models.CharField(max_length=255, db_comment='Correo')
    usu_fecharegistro = models.DateField(db_column='usu_fechaRegistro', db_comment='FechaRegistro')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_usuario'


class BasUsuarioCanal(models.Model):
    usucan_fkusuario = models.ForeignKey(BasUsuario, models.DO_NOTHING, db_column='usucan_fkusuario', db_comment='Usuario')
    usucan_fkcanal = models.ForeignKey(BasCanal, models.DO_NOTHING, db_column='usucan_fkcanal', db_comment='Canal')
    usucan_fechasuscripcion = models.DateField(db_column='usucan_fechaSuscripcion', db_comment='FechaSuscripcion')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_usuario_canal'


class BasVideo(models.Model):
    vid_id = models.AutoField(primary_key=True, db_comment='Id')
    vid_duracionminutovideo = models.IntegerField(db_column='vid_duracionMinutoVideo', db_comment='DuracionMinutoVideo')  # Field name made lowercase.
    vid_fechapublicacionvideo = models.DateField(db_column='vid_fechaPublicacionVideo', db_comment='FechaPublicacionVideo')  # Field name made lowercase.
    vid_cantidadvista = models.IntegerField(db_column='vid_cantidadVista', db_comment='CantidadVista')  # Field name made lowercase.
    vid_urlvideo = models.CharField(db_column='vid_urlVideo', max_length=255, db_comment='UrlVideo')  # Field name made lowercase.
    vid_fkcanal = models.ForeignKey(BasCanal, models.DO_NOTHING, db_column='vid_fkcanal', db_comment='Canal')
    vid_cantidadlike = models.IntegerField(db_column='vid_cantidadLike', db_comment='CantidadLike')  # Field name made lowercase.
    vid_cantidadnomegusta = models.IntegerField(db_column='vid_cantidadNoMeGusta', db_comment='CantidadNoMeGusta')  # Field name made lowercase.
    vid_titulovideo = models.CharField(db_column='vid_tituloVideo', max_length=255, db_comment='TituloVideo')  # Field name made lowercase.
    vid_fktipocontenido = models.ForeignKey(BasTipoContenido, models.DO_NOTHING, db_column='vid_fktipoContenido', db_comment='TipoContenido')  # Field name made lowercase.
    vid_fkcategoriavideo = models.ForeignKey(BasCategoriaVideo, models.DO_NOTHING, db_column='vid_fkcategoriaVideo', db_comment='CategoriaVideo')  # Field name made lowercase.
    vid_fkestadovisibilidadvideo = models.ForeignKey(BasEstadoVisibilidadVideo, models.DO_NOTHING, db_column='vid_fkestadoVisibilidadVideo', db_comment='EstadoVisibilidadVideo')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_video'
