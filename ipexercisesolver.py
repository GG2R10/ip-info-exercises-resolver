def resolve_data_ips(ip):
    # Dividir en IP y Mascara
    partes = ip.split('/')  

    octetos_ip = partes[0].split('.')

    if len(octetos_ip) != 4:
        raise ValueError("La dirección IP debe tener 4 octetos_ip.")

    # Primera parte: Clase
    primera_parte = int(octetos_ip[0])
    if 0 <= primera_parte <= 127:
        clase = 'A'
    elif 128 <= primera_parte <= 191:
        clase = 'B'
    elif 192 <= primera_parte <= 223:
        clase = 'C'
    elif 224 <= primera_parte <= 239:
        clase = 'D'
    elif 240 <= primera_parte <= 255:
        clase = 'E'
    else:
        raise ValueError("Octeto inválido: " + octetos_ip[0])

    # Segunda parte: Mascara
    mascara = ""

    if len(partes) == 2:
        if(partes[1].isdigit()):
            num_bits_mascara = int(partes[1])

            if num_bits_mascara < 0 or num_bits_mascara > 32:
                raise ValueError("Número de bits de mascara inválido: " + partes[1])
            
            for i in range(4):
                if num_bits_mascara >= 8:
                    mascara += "255."
                    num_bits_mascara -= 8
                elif num_bits_mascara > 0:
                    mascara += str(256 - (2 ** (8 - num_bits_mascara))) + "."
                    num_bits_mascara = 0
                else:
                    mascara += "0."
            
            mascara = mascara[:-1]  # Eliminar el último punto

        else:   
            mascara = partes[1]
    else:
        if clase == 'A':
            mascara = '255.0.0.0'
        elif clase == 'B':
            mascara = '255.255.0.0'
        elif clase == 'C':
            mascara = '255.255.255.0'

    # Tercera parte: Direccion IP de Subred
    octetos_mascara = mascara.split('.')
    hosts_por_subred = 0
    posicion_octeto = 0
    valor_octeto_ip = 0

    for octeto in octetos_mascara:
        if octeto != '255':
            hosts_por_subred = 256 - int(octeto)
            posicion_octeto = octetos_mascara.index(octeto)
            break

    valor_octeto_ip = int(octetos_ip[posicion_octeto])
    subred = (valor_octeto_ip // hosts_por_subred) * hosts_por_subred
    
    octetos_subred = octetos_ip.copy()
    octetos_subred[posicion_octeto] = str(subred)
    for i in range(posicion_octeto + 1, 4):
        octetos_subred[i] = '0'

    # Cuarta parte: Direccion IP de Broadcast
    octetos_broadcast = octetos_ip.copy()
    octetos_broadcast[posicion_octeto] = str(subred + hosts_por_subred - 1)
    for i in range(posicion_octeto + 1, 4):
        octetos_broadcast[i] = '255'

    # Quinta Parte: Numero de hosts disponibles
    num_hosts_disponibles = 1    

    for octeto in octetos_mascara:
        if octeto != '255':
            num_hosts_disponibles *= (256 - int(octeto))
    
    num_hosts_disponibles -= 2 # Restar la dirección de subred y la dirección de broadcast

    # Sexta Parte: Imprimir resultados
    print(f"Dirección IP: {partes[0]}")
    print(f"Clase: {clase}")
    print(f"Máscara: {mascara}")
    print(f"Dirección de Subred: {'.'.join(octetos_subred)}")
    print(f"Dirección de Broadcast: {'.'.join(octetos_broadcast)}")
    print(f"Hosts por subred: {hosts_por_subred}")
    print(f"Hosts Disponibles: {num_hosts_disponibles}")
    print("\n")

# Bucle
while True:
    resolve_data_ips(input("Ingresa la IP: "))

