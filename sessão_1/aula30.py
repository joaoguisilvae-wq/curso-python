velocidade = 61
local_carro = 100

RADAR_1 = 60
LOCAL_1 = 101
RADAR_RANGE = 1


vel_carro_passou_radar_1 = velocidade > RADAR_1


range_menos_radar_1 = local_carro >= (LOCAL_1 - 1)
range_mais_radar_1 = local_carro <= (LOCAL_1 + 1)

carro_passou_pelo_radar_1 = range_menos_radar_1 and range_mais_radar_1

carro_multado = carro_passou_pelo_radar_1 and vel_carro_passou_radar_1

if vel_carro_passou_radar_1:
    print("Passou da velocidade")

if carro_passou_pelo_radar_1:
    print("Carro passou pelo radar")


if carro_multado:
    print("carro foi multado")
else:
    print("Estava dentro da vel do radar 1")


# Lógica toda feia
# if velocidade > RADAR_1:
#     print("Passou da velocidade")


# if (
#     local_carro >= (LOCAL_1 - 1)
#     and local_carro <= (LOCAL_1 + 1)
#     and velocidade > RADAR_1
# ):
#     print("carro foi multado")
# else:
#     print("Estava dentro da vel do radar 1")
