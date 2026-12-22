"""Hardware do PS2 SCPH-900xx (mm). Origem: furo S4 da placa-mae; topo da PCB = z 0; X direita, Y para tras, Z para cima.

Classes de confianca:  D documentada | M medida em peca real | C calculada (fotogrametria, 1 sigma no CSV) | E estimada
                       P pendente (chute de projeto que PRECISA de paquimetro) | X decisao de projeto
Para corrigir com medidas reais, crie measured.json ao lado deste arquivo: {"disc_center": [101.6, 9.9], ...} e rode build.py."""
import json, pathlib, types

RAW = {
 # --- gabinete original (mesmo referencial; externo = X+62.5, Y+57, Z+6)
 "case_screws": ([(-52.2,83.5),(-53.1,-19.3),(68.3,70.8),(145.8,84.8),(133.5,-26.0),(64.1,-37.1)],"C","RL FL RC RR FR FC; RL FL passam pela fonte; RC e FC por furos da placa"),
 "seat_z": ([5.5,5.5,-2.9,-1.0,-2.4,-2.9],"X","altura do apoio da cabeca; parafuso de 13 mm"), "screw_l": (13.0,"D","comprimento original"), "case_pilot_d": (2.5,"P","piloto: M3 autoatarraxante; ver cupom"),
 "fit": (0.25,"X","folga por lado entre pecas"), "rod_d": (2.0,"X","eixo da dobradica"),  # nome: (valor, classe, nota)
 # --- placa-mae
 "pcb_t": (1.6,"E","espessura da PCB; a fonte traz 1,2 impresso, a placa-mae nao"),
 "pcb_outline": ([(-2.1,-20),(-2.1,87),(68.5,86.8),(72.8,78),(93.8,78),(93.9,83.1),(125.9,83.1),(126.4,-40.4),(39.7,-39.5),(-57.8,-30.2),(-57.8,-25.6),(-47.2,-25.3),(-45.3,-19.8)],"C","contorno, foto 160176 passo placa"),
 "pcb_screws": ([(.2,72.8),(122.5,73.2),(67.5,41.0),(0,0),(83.9,-4.8),(122.5,-3.9),(42.3,-20.4)],"C","S1 S2 S3 S4 S5 S6 S7"),
 "pcb_pins": ([(122.6,-37.6)],"C","furos sem parafuso H8 e H9 (pinos guia)"),
 "pcb_pin_d": (2.6,"P","diametro do pino guia"),
 "screw_pilot_d": (1.8,"P","piloto do parafuso original Phillips #0; ver cupom"),
 "gnd_hole": ((68.3,70.8),"C","furo aterrado: o parafuso traseiro central do gabinete passa por ele"),
 # --- leitor
 "disc_center": ((101.9,9.8),"C","eixo do prato; a lente cai em x=101,7"),
 "disc_seat_z": (14.7,"C","plano inferior do disco; sigma ~1,0: aferir com calcos"),
 "hub_top_z": (17.6,"C","ponta do eixo"),
 "disc_d": (120.0,"D","ECMA-130 / ECMA-267"), "disc_t": (1.2,"D","ECMA-130 / ECMA-267"),
 "dampers": ([(73.9,-4.6),(137.8,-4.6),(74.4,85.3),(137.4,85.0)],"C","centros dos quatro amortecedores FL FR BL BR"),
 "damper_top_z": (9.2,"C","topo da borracha"), "damper_h": (6.4,"E","altura da borracha"), "damper_d": (9.0,"C","diametro"),
 "damper_pin_d": (3.4,"P","furo do amortecedor"), "shim_nominal": (1.0,"X","anel sob o amortecedor: troca corrige a altura do disco"),
 # --- fonte
 "psu_pins": ([(-52.2,83.5),(-53.1,-19.3)],"C","furos P1 e P2"), "psu_screw": ((-12.4,84.9),"C","parafuso P3"),
 "psu_box": ((-59.4,-7.4,-25.7,89.5),"C","x0 x1 y0 y1"), "psu_top_z": (14.4,"C","topo da placa da fonte, sigma 1,4"), "psu_pcb_t": (1.2,"D","impresso na placa: PWB t=1.2mm"),
 "psu_pin_d": (4.2,"P","furo medido em foto ~5 mm"), "psu_solder_h": (2.0,"E","altura das soldas acima da placa"),
 # --- conectores (x0,x1,z0,z1); X calculado, Z estimado
 "ctrl_block": ((-59.6,39.4,-3.4,17.4),"E","bloco controles + Memory Card; X calculado, Z estimado"), "ctrl_front_y": (-50.8,"E","corpo do bloco; as tomadas entram na janela"),
 "usb": ([(44.4,58.4,0.0,6.4),(69.6,83.4,0.0,6.4)],"E","X calculado, Z estimado"),
 "inlet": ((-44.2,-21.0,-1.8,15.8),"C","entrada AC"), "av": ((-1.4,21.3,1.6,10.0),"C","AV MULTI OUT"),
 "optical_out": ((25.6,35.9,1.0,11.3),"C","DIGITAL OUT"), "rj45": ((40.2,57.6,0.0,13.7),"C","NETWORK"), "rear_conn_y": (95.0,"C","face traseira dos conectores, +-1,5"),
 "sensor_pcb": ((132.0,170.0,-3.0,16.0),"E","placa POWER/sensor; X calculado, Z estimado"), "sensor_pcb_y": (-46.4,"C","plano da placa"),
 "power_sw": ((156.5,14.0),"E","x calculado; z pelo centro do botao original"), "power_sw_y": (-49.4,"C","face do botao tatil"), "ir_rx": ((145.8,9.0),"P","receptor IR; conferir por revisao"),
 # --- ventoinha
 "fan": ((22.6,55.9,25.8),"C","centro e raio do corpo"), "fan_outlet": ((-5.3,32.0,11.5,17.6),"E","X calculado, Z estimado"), "fan_out_y": (93.2,"C","boca de saida"),
}
_f = pathlib.Path(__file__).with_name("measured.json")
if _f.exists():
    for k, v in json.loads(_f.read_text()).items():
        if k not in RAW: raise KeyError(f"measured.json: parametro desconhecido '{k}'")
        RAW[k] = (v, "M", RAW[k][2] + " [measured.json]")
P = types.SimpleNamespace(**{k: v[0] for k, v in RAW.items()})
# ---- v2: escala. RAW interno veio de fotos com escala livre; portas externas (4 fotos com 230 x 152 oficiais) mostram que estava 2,1% grande.
# Mesma folga vista na CR2032 (20,46 x 20 mm) e num QFP (28,56 x 28 mm).
K=.979
def _s(v): return tuple(_s(i) for i in v) if isinstance(v,(tuple,list)) and not isinstance(v,list) else [_s(i) for i in v] if isinstance(v,list) else round(v*K,2)
BR=types.SimpleNamespace(**vars(P))                                   # valores brutos, usados so para gerar os envelopes
for _k in "pcb_outline pcb_screws pcb_pins gnd_hole disc_center disc_seat_z hub_top_z dampers damper_top_z damper_h damper_d psu_pins psu_screw psu_box psu_top_z fan fan_outlet fan_out_y sensor_pcb_y power_sw_y".split():
    if RAW[_k][1]!="M": setattr(P,_k,_s(getattr(P,_k)))
# placa GH-072-42: measure_joint.py (3 fotos + passo de norma dos chips e do USB; 1 sigma ~0,3 mm). Origem segue no furo S4.
_B=dict(pcb_screws=[(-.1,71.56),(118.81,71.17),(65.45,39.88),(0,0),(81.42,-4.64),(118.74,-3.65),(40.97,-19.85)],pcb_pins=[(118.68,-36.1)],gnd_hole=(66.45,69.52),
 pcb_outline=[(-2.9,-19.75),(-3.6,86.3),(66.9,85.6),(69.5,75.8),(78.4,71.0),(91.4,71.0),(91.5,81.2),(122.7,81.1),(122.5,-39.0),(38.4,-38.9),(-59.2,-29.6),(-59.2,-26.0),(-49.3,-26.0),(-45.8,-19.85)])
for _k,_v in _B.items():
    if RAW[_k][1]!="M": setattr(P,_k,_v)
# measure_inside.py: suportes do leitor e fonte (foto + furos da placa); ventoinha NMB BM5913 = 59 x 13 mm pelo codigo do fabricante, comprimento conferido na foto
_B=dict(dampers=[(71.9,-4.45),(134.1,-4.9),(72.7,83.8),(134.1,83.35)],psu_screw=(-12.6,83.05),fan=(21.7,54.7,25.1),fan_outlet=(-3.9,32.8,11.26,17.23),fan_out_y=90.0)
for _k,_v in _B.items():
    if RAW[_k][1]!="M": setattr(P,_k,_v)
P.fan_z=(4.4,17.4)       # 13 mm (codigo da peca); topo logo abaixo do deck original, que passa por cima dela
P.pcb_center_hole=(71.9,-4.2); P.pcb_front_hole=(62.26,-35.86); P.battery=(72.7,-22.8)
_F=dict(case_screws=[P.psu_pins[0],P.psu_pins[1],P.gnd_hole,(142.7,83.0),(132.3,-25.8),(62.26,-35.86)],seat_z=[5.2,5.2,-2.5,-1.5,-2.6,-2.6],
 inlet=(-43.2,-20.6,-2.0,15.3),av=(-.5,21.65,1.6,9.6),optical_out=(26.05,36.0,1.0,10.8),rj45=(40.55,57.7,0.,13.0),   # x0 x1 z0 z1 medidos por fora
 usb=[(43.2,56.4,-3.0,2.4),(68.3,81.5,-3.0,2.4)],rear_conn_y=93.0,power_sw=(153.2,13.9),ctrl_block=(-59.8,38.6,-2.9,17.0),ctrl_front_y=-50.4)
for _k,_v in _F.items():
    if RAW[_k][1]!="M": setattr(P,_k,_v)            # measured.json sempre manda
