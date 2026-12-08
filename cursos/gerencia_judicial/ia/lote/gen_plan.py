# -*- coding: utf-8 -*-
"""Gerencia judicial, VIDEOS IA (7 dic 2026): escribe plan_gjia<clave>.py desde el Scribe de la fuente.
Uso: gen_plan.py <pieza>   (p. ej. U1_INICIO). Necesita D:/DAE/_tmp/gj_ia/stt/F_<pieza>.json y la fuente en 01 VIDEO.
Entra medio segundo antes de la primera palabra y 0,8 s despues de la ultima (como Estandares). Lower third al segundo
1,2 de la primera palabra, 8 s. Los cartones arrancan en la frase que los dispara (texto exacto del guion)."""
import json, re, subprocess, glob, os, sys
FB = glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin')[0]
REPO = 'D:/DAE/_repo/cursos/gerencia_judicial/ia/'
STT = 'D:/DAE/_tmp/gj_ia/stt/'
RAIZ = 'E:/DAE MASTER/PRIORIDAD 2/CURSO - GERENCIA JUDICIAL/VIDEOS IA/'
# pieza: (plan, u, tipo, nombre fuente, titulo, cartones[(clave, frase inicio, frase fin | segundos, tipo, args)])
P = {
 'U1_INICIO': ('plan_gjiau1i', 1, 'INICIO', 'gj_u1i', 'Inicio de la unidad 1', [
    ('c_t1', 'El primero ubica', 8.5, 'ante', ('Primer tema', 'Marco institucional y direccionamiento estrat\u00e9gico de la Fiscal\u00eda General de la Naci\u00f3n')),
    ('c_t2', 'El segundo trata', 7.5, 'ante', ('Segundo tema', 'Pol\u00edtica criminal: conceptos, instrumentos y actores')),
    ('c_t3', 'El tercero estudia', 8.0, 'ante', ('Tercer tema', 'Justicia premial como herramienta de gesti\u00f3n: m\u00e1s all\u00e1 de lo jur\u00eddico')),
    ('c_rec', 'Mi recomendaci\u00f3n', 'el aprendizaje.', 'tit', ('Recomendaci\u00f3n', 'Descargue los recursos acad\u00e9micos de la unidad.\\nTenga a la mano la Resoluci\u00f3n 0412 de 2024.')),
 ]),
 'U2_INICIO': ('plan_gjiau2i', 2, 'INICIO', 'gj_u2i', 'Inicio de la unidad 2', [
    ('c_pers', 'hay personas', 'en la ventanilla.', 'tit', ('Ninguna estrategia se ejecuta sola', 'Entre la decisión de priorizar un fenómeno criminal y el resultado que se espera hay personas.')),
    ('c_dirig', 'Cualquier formación', 'dirigir un equipo.', 'cita', ('Cualquier formación, y para el caso la jurídica, prepara bien para muchas cosas, pero rara vez para dirigir un equipo.',)),
    ('c_jefe', 'no es lo mismo ser jefe', 'se gana.', 'tit', ('No es lo mismo ser jefe que ser líder', 'El cargo otorga autoridad; el liderazgo se gana.')),
    ('c_comp', 'Un jefe puede obtener', 'marca la diferencia.', 'cita', ('Un jefe puede obtener obediencia; un líder obtiene compromiso.',)),
    ('c_igual', 'Hay en esta unidad una idea', 'otro del escritorio.', 'tit', ('La igualdad material y los ajustes razonables', 'Tratar a cada persona según sus necesidades, sin caer en estereotipos ni sustituir su voluntad.')),
    ('c_idea', 'Quien aprende a liderar', 'olvidar a la persona.', 'cita', ('Quien aprende a liderar sin homogeneizar aprende también a perseguir el delito sin olvidar a la persona.',)),
    ('c_cuid', 'Pretende algo más modesto', 'resultados del despacho.', 'cita', ('Que cada servidor asuma el cuidado de su equipo como parte de su responsabilidad por los resultados del despacho.',)),
 ]),
 'U3_INICIO': ('plan_gjiau3i', 3, 'INICIO', 'gj_u3i', 'Inicio de la unidad 3', [
    ('c_met', 'Esa sensación no es', 'propone ese método.', 'cita', ('Esa sensación no es un problema de esfuerzo; es un problema de método.',)),
    ('c_dps1', 'Drucker enseñó', 'aquello que hace valiosa', 'cita', ('Drucker: gestionar por objetivos\nPorter: identificar aquello que hace valiosa a una organización',)),
    ('c_dps2', 'Senge a concebir', 'capaces de aprender.', 'cita', ('Senge: concebir las instituciones como sistemas capaces de aprender',)),
    ('c_preg', 'responden a preguntas', 'qué hacemos cuando no.', 'cita', ('Qué debemos lograr, cómo sabremos si lo estamos logrando y qué hacemos cuando no.',)),
    ('c_ciclo1', 'El recorrido sigue el ciclo', 'tableros de control.', 'tit', ('Cuatro momentos', 'Planeación\nGestión de la carga de trabajo')),
    ('c_ciclo2', 'Después la toma de decisiones', 'planes de mejora.', 'tit', ('Cuatro momentos', 'Toma de decisiones basada en evidencia\nEvaluación del desempeño y planes de mejora')),
    ('c_riesgo', 'Medir puede convertirse', 'sofisticada de burocracia.', 'cita', ('Medir puede convertirse en un fin en sí mismo, y los indicadores, en una forma sofisticada de burocracia.',)),
    ('c_efic', 'eficiencia no es eficientismo', 'sobra.', 'tit', ('Eficiencia no es eficientismo', 'Un indicador vale en la medida en que ayuda a decidir mejor; si no cambia ninguna decisión, sobra.')),
    ('c_frutos', 'Sus mejores frutos', 'pueden aprovecharlo.', 'tit', ('La evaluación del desempeño', 'Sus mejores frutos aparecen cuando se usa para comprender qué funcionó, qué falló y qué debe ajustarse.')),
    ('c_disc', 'Lo que importa no es', 7.0, 'cita', ('Lo que importa no es el tamaño del despacho, sino la disciplina con que se gestiona.',)),
    ('c_tres1', 'tres elementos complementarios', 'Gestión Integral', 'tit', ('Tres elementos complementarios', 'Gestión por procesos y Sistema de Gestión Integral')),
    ('c_tres2', 'la priorización de la acción penal', 'mediante indicadores.', 'tit', ('Tres elementos complementarios', 'Priorización de la acción penal con enfoque territorial\nMedición de resultados mediante indicadores')),
    ('c_noc', 'No consiste en aumentar', 'de la función penal.', 'cita', ('No consiste en aumentar mecánicamente el número de actuaciones ni en trasladar modelos empresariales al ejercicio de la función penal.',)),
    ('c_de', 'titulado', 9.0, 'ante', ('Direccionamiento Estratégico 2024-2028', '«Experiencia e innovación al servicio de la justicia»')),
    ('c_pil1', 'Esta unidad se conecta con', 'enfoque territorial', 'tit', ('Dos de sus cinco pilares', 'Primero: priorizar las investigaciones con enfoque territorial')),
    ('c_pil2', 'y el quinto implementar', 7.0, 'tit', ('Dos de sus cinco pilares', 'Quinto: implementar indicadores compatibles con las metas institucionales')),
    ('c_datos', 'transformar datos en evidencia', 'resultados verificables.', 'cita', ('Transformar datos en evidencia, evidencia en planes y planes en resultados verificables.',)),
    ('c_aprend1', 'el participante aprenderá a', 'desempeño del equipo', 'tit', ('El participante aprenderá a', 'Planificar los servicios de su dependencia\nGestionar la carga de trabajo')),
    ('c_aprend2', 'tomar decisiones basadas en evidencia', 'crecimiento institucional.', 'tit', ('El participante aprenderá a', 'Tomar decisiones basadas en evidencia\nEvaluar el desempeño y construir planes de mejora')),
    ('c_kolb1', 'Cada componente sigue el ciclo', 'reflexionar sobre ella', 'tit', ('Ciclo de aprendizaje experiencial de Kolb', 'Partir de una experiencia concreta\nReflexionar sobre ella')),
    ('c_kolb2', 'conceptualizar a la luz', 'propia realidad.', 'tit', ('Ciclo de aprendizaje experiencial de Kolb', 'Conceptualizar\nExperimentar activamente')),
    ('c_perfil', 'Esta unidad está diseñada para servidores', 10.0, 'tit', ('Perfil de entrada', 'Servidores de la Fiscalía que ya conocen el funcionamiento general de la entidad y su marco normativo básico.')),
 ]),
 'U4_INICIO': ('plan_gjiau4i', 4, 'INICIO', 'gj_u4i', 'Inicio de la unidad 4', [
    ('c_nota', 'Para dar concreción a los conceptos', 'su propio despacho.', 'tit', ('Nota de alcance', 'La competencia que se desarrolla es la misma para cualquier servidor, aplicada a la escala de su propio despacho.')),
    ('c_red', 'se inserta en una red', 'resultado misional.', 'cita', ('Una red de personas, dependencias, capacidades, información y actores externos que pueden incidir en el resultado misional.',)),
    ('c_signif', 'Significa reconocer qué corresponde', 'a mejores decisiones.', 'cita', ('Significa reconocer qué corresponde hacer desde el propio rol, cuándo se requiere coordinación, cuándo debe solicitarse apoyo o escalarse una situación.',)),
    ('c_ensayo', 'Esta unidad existe porque', 'manera deliberada.', 'cita', ('Una de las partes del cargo que con más frecuencia se aprende por ensayo y error, en lugar de enseñarse de manera deliberada.',)),
    ('c_desaf1', 'Los desafíos que se estudian', 'despacho judicial', 'tit', ('Los desafíos de esta unidad', 'Una solicitud a otra dependencia que no avanza\nUna actuación urgente')),
    ('c_desaf2', 'una autoridad territorial que solicita', 'no está esclarecido.', 'tit', ('Los desafíos de esta unidad', 'Una autoridad territorial que solicita información\nUn medio de comunicación que exige una respuesta inmediata')),
    ('c_preg', 'la pregunta no es simplemente', 'solicitar apoyo o escalar.', 'cita', ('La pregunta no es simplemente quién tiene más autoridad, sino qué puede hacer el servidor desde su propio rol.',)),
    ('c_coord', 'La coordinación interinstitucional por eso', 'margen de actuación propio.', 'tit', ('La coordinación interinstitucional', 'Es una capacidad de gestión que atraviesa los distintos roles y niveles de responsabilidad de la Fiscalía.')),
    ('c_circ1', 'Esta unidad recorre', 'competencias propias', 'tit', ('Cuatro círculos', 'Dentro de la Fiscalía\nPolicía Judicial, Rama Judicial y otras entidades')),
    ('c_circ2', 'la lleva al territorio', 'situaciones de alta visibilidad.', 'tit', ('Cuatro círculos', 'Territorio y gobernanza multinivel\nVocería institucional y comunicación')),
    ('c_hilo', 'El hilo conductor no es', 'conocimiento institucional.', 'cita', ('El hilo conductor no es simplemente coordinar, sino gestionar interdependencias para proteger resultados misionales.',)),
 ]),
 'U1_CIERRE': ('plan_gjiau1c', 1, 'CIERRE', 'gj_u1c', 'Cierre de la unidad 1', [
    ('c_i1', 'Primera la estrategia no es', 'y qué se mide.', 'ante', ('Primera idea', 'La estrategia no es un documento lejano')),
    ('c_i2', 'Segunda la política criminal', 'cada día.', 'ante', ('Segunda idea', 'La política criminal no se decide solo en el Congreso: usted la ejerce cada día')),
    ('c_i3', 'Y tercera la discrecionalidad', 'respeto por las víctimas.', 'ante', ('Tercera idea', 'La discrecionalidad del fiscal es reglada')),
    ('c_efic', 'Cerrar más procesos', 'es eficientismo.', 'cita', ('Cerrar más procesos sin esas condiciones no es eficiencia, es eficientismo.',)),
    ('c_neg', 'lo que distingue el allanamiento', 'consenso con la Fiscalía.', 'cita', ('Lo que distingue el allanamiento del preacuerdo es la negociación.',)),
    ('c_vict', 'la víctima debe ser informada', 6.0, 'cita', ('La víctima debe ser informada y escuchada, pero participar no es vetar.',)),
    ('c_prueba', 'aceptar cargos no releva', 'mínimo de prueba.', 'cita', ('Aceptar cargos no releva al Estado de contar con un mínimo de prueba.',)),
    ('c_oport', 'la vía es el principio', 'antes de avanzar', 'tit', ('Colaboración eficaz', 'La vía es el principio de oportunidad con su causal y su control judicial, no el preacuerdo.')),
    ('c_tarea', 'lleve una tarea a su despacho', 'los moverían.', 'tit', ('Lleve una tarea a su despacho', 'Identifique tres casos que hoy esperan en fila y pregúntese qué criterios de priorización los moverían.')),
 ]),
 'U2_CIERRE': ('plan_gjiau2c', 2, 'CIERRE', 'gj_u2c', 'Cierre de la unidad 2', [
    ('c_igual', 'tratar a todos exactamente igual', 'exigencia probatoria.', 'cita', ('Tratar a todos exactamente igual no siempre garantiza la igualdad.',)),
    ('c_idea', 'Quien aprende a liderar', 'Cuáles eran?', 'cita', ('Quien aprende a liderar sin homogeneizar, aprende también a perseguir el delito sin olvidar a la persona.',)),
    ('c_barrera', 'Es identificar la barrera', 'conserve su función.', 'cita', ('Identificar la barrera y ajustar el entorno para que se conserve su función.',)),
    ('c_su', 'corresponden apoyos', 'Corte Constitucional.', 'tit', ('Sentencia SU-512 de 2024, Corte Constitucional', 'Corresponden apoyos y ajustes de procedimiento.')),
    ('c_ester', 'Decidir que una víctima', 'máxima de la experiencia.', 'cita', ('Decidir que una víctima no tenía miedo porque regresó con el agresor es un estereotipo, no una máxima de la experiencia.',)),
    ('c_tarea', 'Una tarea para su despacho', 'que necesita?', 'tit', ('Una tarea para su despacho', 'Elija a un colaborador e identifique su nivel de disposición frente a una tarea clave.')),
    ('c_u3', 'pasaremos de las personas', 'decidir y mejorar.', 'ante', ('En la unidad 3', 'Planear, medir, decidir y mejorar')),
 ]),
 'U3_CIERRE': ('plan_gjiau3c', 3, 'CIERRE', 'gj_u3c', 'Cierre de la unidad 3', [
    ('c_ind', 'cada indicador debe responder', 'me permite tomar?', 'tit', ('Cada indicador debe responder a una pregunta', '¿Qué decisión me permite tomar?')),
    ('c_eval', 'La evaluación del desempeño es', 'revisan periódicamente.', 'cita', ('La evaluación del desempeño es una herramienta de aprendizaje, no de fiscalización.',)),
    ('c_obj', 'Un buen objetivo en clave', 'con qué medio.', 'tit', ('Un buen objetivo', 'Precisa qué, cuándo, en qué plazo y con qué medio.')),
    ('c_porter', 'La ventaja competitiva de Porter', 'mayor impacto.', 'tit', ('La ventaja competitiva de Porter', 'Concentrar los recursos donde hay mayor impacto.')),
    ('c_crit', 'Los criterios de priorización', 'no es criterio.', 'tit', ('Criterios de priorización de la Resolución 0562', 'Objetivo, subjetivo y complementario.')),
    ('c_senal', 'una señal aislada no es', 'por su cuenta.', 'cita', ('Una señal aislada no es un patrón.',)),
    ('c_ind3', 'lleve esa tarea a su despacho', 'cada uno empeorara.', 'tit', ('Defina tres indicadores', 'Uno de gestión, uno de resultado, uno de oportunidad.')),
 ]),
 'U4_CIERRE': ('plan_gjiau4c', 4, 'CIERRE', 'gj_u4c', 'Cierre de la unidad 4', [
    ('c_func', 'La dirección funcional no es', 'presionar su decisión.', 'cita', ('La dirección funcional no es mando jerárquico. Coordinar con el juez no es presionar su decisión.',)),
    ('c_voc', 'Y la vocería es', 'atributo personal.', 'cita', ('La vocería es una función institucional, no un atributo personal.',)),
    ('c_diag', 'el primer paso es diagnosticar', 'o de influencia.', 'tit', ('El primer paso es diagnosticar la relación', 'Jerárquica, funcional, de coordinación o de influencia.')),
    ('c_escalar', 'Escalar es un modo', 'el paso previo.', 'cita', ('Escalar es un modo de intervención, no es el paso previo.',)),
    ('c_verbo', 'Ajuste el verbo', 'o propongo?', 'cita', ('Ajuste el verbo a la relación: ¿exijo, solicito o propongo?',)),
    ('c_hito', 'Un hito necesita', 'evidencia verificable.', 'tit', ('Un hito necesita cuatro elementos', 'Qué significa terminado, un responsable, una fecha cuando la criticidad lo exija y evidencia verificable.')),
    ('c_esc', 'Un escalamiento de calidad', 'nunca por frustración.', 'tit', ('Un escalamiento de calidad', 'Se activa por criterios objetivos, nunca por frustración.')),
    ('c_apr', 'Esa diferencia entre la primera', 7.0, 'cita', ('Esa diferencia entre la primera y la segunda respuesta es su aprendizaje.',)),
 ]),
 'CURSO_INICIO': ('plan_gjiaci', 0, 'INICIO', 'gj_curso_inicio', 'Introducción al curso', [
    ('c_daniel', 'me acompañó como investigador auxiliar', 'magíster en Derecho.', 'ante', ('Investigador auxiliar', 'Daniel Antonio Niño Carreño')),
    ('c_const', 'la calidad de la respuesta institucional', 'investiga y acusa.', 'cita', ('La calidad de la respuesta institucional y funcional dentro del sistema penal no depende solo del conocimiento jurídico de quien investiga y acusa.',)),
    ('c_desb', 'Un fiscal puede dominar', 'busca resolver.', 'cita', ('Un fiscal puede dominar el derecho penal y, aun así, ver cómo su despacho se desborda.',)),
    ('c_gest', 'Gestionar en este sentido', 'misional esperado.', 'tit', ('Gestionar', 'Es crear las condiciones para que una decisión jurídicamente competente pueda ejecutarse y producir el efecto misional esperado.')),
    ('c_m1', 'y la misión institucional', 'territorio nacional', 'tit', ('Misión de la Fiscalía', 'La Fiscalía General de la Nación garantiza el derecho al acceso a la justicia de los habitantes del territorio nacional,')),
    ('c_m2', 'por medio de la investigación', 'debido proceso.', 'cita', ('por medio de la investigación de las conductas punibles, el ejercicio de la acción penal y de la acción de extinción del derecho de dominio, en el marco del debido proceso.',)),
    ('c_m3', 'protege los derechos a la verdad', 'política criminal del Estado.', 'cita', ('Así mismo, protege los derechos a la verdad y a la reparación de las víctimas de los delitos y participa activamente en el diseño y la ejecución de la política criminal del Estado.',)),
    ('c_prop', 'El propósito del curso', 'y en cada oficina.', 'cita', ('Que esa estrategia deje de ser un documento institucional y se convierta en criterio de decisión cotidiana en cada despacho y en cada oficina.',)),
    ('c_pil1', 'En esta oportunidad pilares', 'atención a las víctimas', 'tit', ('Prioridades estratégicas', 'Priorización territorial\nAnálisis criminal y tecnología\nAtención a las víctimas')),
    ('c_pil2', 'y la terminación anticipada', 'este órgano judicial.', 'tit', ('Prioridades estratégicas', 'Terminación anticipada y juicio\nIndicadores de gestión y resultados')),
    ('c_quien', 'El curso está dirigido', 'gerencia pública.', 'tit', ('A quién se dirige', 'A todos los servidores de la Fiscalía General de la Nación. No supone formación previa en gerencia pública.')),
    ('c_conv', 'se trata de una convención pedagógica', 'despacho u oficina.', 'cita', ('La competencia que se desarrolla es la misma para cualquier servidor, aplicada a la escala de su propio despacho u oficina.',)),
    ('c_enf', 'El curso sigue el ciclo', 'su criterio.', 'tit', ('Enfoque pedagógico', 'El ciclo de aprendizaje experiencial de Kolb: cada tema parte de un caso realista y pide una decisión inicial.')),
    ('c_calib', 'Un segundo principio', 'lo que debe escalar.', 'tit', ('La calibración al alcance real del cargo', 'Lo que puede ordenar\nLo que debe solicitar o negociar\nLo que debe escalar')),
    ('c_eval', 'La evaluación combina', 'más que recordar.', 'tit', ('La evaluación', 'Chequeos formativos sin nota, con retroalimentación inmediata, y evaluaciones calificadas.')),
 ]),
 'CURSO_CIERRE': ('plan_gjiacc', 0, 'CIERRE', 'gj_curso_cierre', 'Cierre del curso', [
    ('c_rec', 'El recorrido del curso va', 'decisión concreta.', 'tit', ('El recorrido del curso', 'Del marco general a la decisión concreta.')),
    ('c_conv', 'todas convergen en la misma', 'propio despacho.', 'cita', ('Cómo convertir la misión institucional en resultados verificables desde el propio despacho.',)),
    ('c_l1', 'La primera lección es', 'y qué se mide.', 'ante', ('Primera lección', 'La estrategia no es un documento lejano')),
    ('c_efic', 'cerrar más procesos sin legalidad', 'sino eficientismo.', 'cita', ('Cerrar más procesos sin legalidad, prueba suficiente, proporcionalidad y respeto por las víctimas no es eficiencia, sino eficientismo.',)),
    ('c_l2', 'La segunda es que', 'frente a las ausencias.', 'ante', ('Segunda lección', 'Los resultados los producen personas')),
    ('c_igual', 'tratar a todos exactamente igual', 'garantiza la igualdad', 'cita', ('Tratar a todos exactamente igual no siempre garantiza la igualdad.',)),
    ('c_l3', 'La tercera es que', 'qué decisión permiten tomar.', 'ante', ('Tercera lección', 'Gestionar exige medir para decidir')),
    ('c_eval', 'La evaluación del desempeño es', 'con periodicidad.', 'cita', ('La evaluación del desempeño es una herramienta de aprendizaje, no de fiscalización.',)),
    ('c_l4', 'La cuarta es que', 'comunica con la ciudadanía.', 'ante', ('Cuarta lección', 'Ningún resultado depende solo de la Fiscalía')),
    ('c_lim', 'la dirección funcional no es', 'atributo personal.', 'cita', ('La dirección funcional no es mando jerárquico\nLa coordinación con el juez no es presión sobre su decisión\nLa vocería es una función institucional, no un atributo personal',)),
    ('c_apr', 'aparece además una idea transversal', 'aprendizaje institucional.', 'ante', ('Una idea transversal', 'El aprendizaje institucional')),
    ('c_senal', 'Una experiencia aislada es', 'por sí mismo.', 'cita', ('Una experiencia aislada es una señal que debe documentarse, contrastarse y canalizarse a la instancia competente, nunca un patrón que el servidor declara por sí mismo.',)),
    ('c_serv', 'El servidor que completa', 'que no tiene.', 'cita', ('Decide con criterio dentro de su competencia, sin pasividad frente a lo que le corresponde y sin extralimitación de una autoridad que no tiene.',)),
    ('c_cuando', 'sabe cuándo ordenar', 'útil para la institución.', 'cita', ('Sabe cuándo ordenar, cuándo coordinar, cuándo negociar y cuándo escalar.',)),
    ('c_mis', 'Su sentido está en', 'administración de justicia.', 'cita', ('Acceso a la justicia, verdad y reparación para las víctimas, y una respuesta penal pronta, pertinente y eficaz.',)),
    ('c_prop', 'El curso habrá cumplido', 'trabajo diario.', 'cita', ('El curso habrá cumplido su propósito si cada participante regresa a su despacho con herramientas concretas para acercar esa promesa a la realidad de su trabajo diario.',)),
 ]),
}


# Piezas de dos partes: la costura se quita y la primera frase de la parte 2 va en plano cerrado (8 dic 2026).
TRAMOS_ESPECIALES = {
    'U3_INICIO': '[(0.66, 197.60), (199.12, 204.42, CERRADO), (204.42, 337.48)]',
}


def norm(s):
    return re.sub(r'[^\w ]', '', s.lower())


def buscar(w, frase, desde=0):
    f = norm(frase).split()
    for i in range(desde, len(w) - len(f) + 1):
        if [norm(x['text']) for x in w[i:i + len(f)]] == f:
            return i, i + len(f) - 1
    raise ValueError('no encuentro: ' + frase)


def fps(f):
    r = subprocess.run([FB + '/ffprobe.exe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate,nb_frames:format=duration', '-of', 'json', f], capture_output=True, text=True)
    j = json.loads(r.stdout); a, b = j['streams'][0]['r_frame_rate'].split('/')
    return float(a) / float(b), float(j['format']['duration'])


def main(pieza):
    nom, u, tipo, fuente, titulo, cart = P[pieza]
    carpeta = 'UNIDAD %d/%s' % (u, tipo) if u else 'CURSO/' + tipo
    src = RAIZ + carpeta + '/01 VIDEO/' + fuente + '_fuente.mp4'
    fq, dur = fps(src)
    tr_especial = TRAMOS_ESPECIALES.get(pieza)
    j = json.load(open(STT + 'F_' + pieza + '.json', encoding='utf-8'))
    w = [x for x in j['words'] if x['type'] == 'word']
    a, b = max(0.0, w[0]['start'] - 0.5), min(dur - 0.04, w[-1]['end'] + 0.8)
    lt0 = w[0]['start'] + 1.2
    items = ['    (\'lt01\', \'lt\', %.2f, %.2f, PROFE),' % (lt0, lt0 + 8.0)]
    notas = []
    cs = []
    for clave, f0, fin, kind, args in cart:
        i0, _ = buscar(w, f0)
        t0 = w[i0]['start'] - 0.10
        if isinstance(fin, str):
            _, i1 = buscar(w, fin, i0)
            t1 = w[i1]['end'] + 0.40
        else:
            t1 = t0 + fin
        t0 = max(t0, lt0 + 8.0 + 0.30)     # ni un cuadro encima del lower third
        cs.append([t0, t1, clave, kind, args])
    cs.sort()
    for k in range(len(cs) - 1):          # pegados, nunca encimados (8 dic 2026)
        cs[k][1] = min(cs[k][1], cs[k + 1][0] - 0.04)
    for t0, t1, clave, kind, args in cs:
        if kind == 'cita':
            items.append('    (%r, \'carton\', %.2f, %.2f, cita(%r)),' % (clave, t0, t1, args[0]))
        else:
            fn = 'c_ante' if kind == 'ante' else 'c_tit'
            items.append('    (%r, \'carton\', %.2f, %.2f, %s(%r, %r)),' % (clave, t0, t1, fn, args[0], args[1]))
        notas.append('%s %.2f-%.2f' % (clave, t0, t1))
    pal = len(w)
    txt = """# -*- coding: utf-8 -*-
r\"\"\"%s de \u00abGerencia judicial\u00bb, VIDEOS IA (7 dic 2026). **Entrega provisional** (ver `base_gj_ia`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/%s_fuente.mp4` = `00 RENDERS HEYGEN/GJ_%s_P1_heygen_standard.mp4`: avatar profe 2, voz Profe 2,
Avatar 6 Standard, 1080p, %.3f c/s, %.2f s. Guion aprobado: `00 GUIONES/GJ_%s.txt` (partes en `00 GUIONES/partes`).

**Cotejo.** Scribe sobre la fuente: %d palabras; primera %.2f s, \u00faltima %.2f s. Entra de %.2f a %.2f s.
Cartones: %s.
\"\"\"
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_ia import *  # noqa: E402,F401,F403
from base_gj_ia import armar_unidad, armar_curso, PROFE, c_ante, c_tit, cita, CERRADO  # noqa: E402

globals().update(%s)
VERSION = 3

ITEMS = [
%s
]
""" % (titulo, fuente, pieza, fq, dur, pieza, pal, w[0]['start'], w[-1]['end'], a, b, '; '.join(notas),
       ("armar_unidad(%d, '%s', %s, %s)" % (u, tipo, tr_especial or '[(%.2f, %.2f)]' % (a, b), ('%g' % fq))) if u else ("armar_curso('%s', %s, %s)" % (tipo, tr_especial or '[(%.2f, %.2f)]' % (a, b), ('%g' % fq))),
       '\n'.join(items))
    open(REPO + nom + '.py', 'w', encoding='utf-8').write(txt)
    print(txt)


if __name__ == '__main__':
    main(sys.argv[1])
