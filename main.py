import os
import DAO.CRUDCliente
from DTO.Tipo import Tipo_Usuario
from DTO.Cliente import Cliente
from UTILS.errorhandler import ErrorHandler

ErrorHandler.setup_logging()


def menuprincipal():
    os.system('cls')
    print("==================================")
    print("MENU PRINCIPAL")
    print("==================================")
    print("1. INGRESAR")
    print("2. MOSTRAR")
    print("3. MODIFICAR")
    print("4. ELIMINAR")
    print("5. SALIR")
    print("==================================")


def menumostar():
    os.system('cls')
    print("==================================")
    print("MENU MOSTRAR")
    print("==================================")
    print("1. MOSTRAR TODO")
    print("2. MOSTRAR UNO")
    print("3. MOSTRAR PARCIAL")
    print("4. VOLVER")
    print("==================================")


def ingresardatos():
    os.system('cls')
    print("==================================")
    print("Ingresar datos cliente")
    print("==================================")
    run = input("INGRESE RUN: ")
    nombre = input("INGRESE NOMBRE: ")
    apellido = input("INGRESE APELLIDO: ")
    direccion = input("INGRESE DIRECCION: ")
    fono = input("INGRESE TELEFONO: ")
    correo = input("INGRESE CORREO: ")

    # se recorre los tipos
    try:
        datos = DAO.CRUDCliente.mostrartipos()
        print("==================================")
        for dato in datos:
            print("CODIGO: {} - {}.".format(dato[0], dato[1]))

        print("==================================")

        # Validación para ingresar un tipo válido
        while True:
            tipo_input = input("Ingrese el código del tipo de cliente: ")
            if tipo_input.isdigit():
                tipo = int(tipo_input)
                break
            else:
                print(
                    "Por favor, ingrese un número válido para el código del tipo de cliente.")

        while True:
            monto_input = input("INGRESE EL MONTO DE CREDITO: ")
            if monto_input.isdigit():
                monto = int(monto_input)
                break
            else:
                print("Por favor, ingrese un monto válido.")

        c = Cliente(run, nombre, apellido, direccion,
                    fono, correo, tipo, monto, deuda=0)
        DAO.CRUDCliente.agregar(c)
    except Exception as e:
        ErrorHandler.manejar_error(e)


def mostrar():
    while True:
        menumostar()
        op2 = int(input("INGRESE OPCION: "))
        try:
            if op2 == 1:
                mostrartodo()
                input("PRESIONE ENTER PARA CONTINUAR")
            elif op2 == 2:
                mostraruno()
            elif op2 == 3:
                mostrarparcial()
            elif op2 == 4:
                break
            else:
                print("OPCION FUERA DE RANGO")
        except Exception as e:
            ErrorHandler.manejar_error(e)


def mostrartodo():
    os.system('cls')
    print("==================================")
    print("MUESTRA TODOS LOS CLIENTES")
    print("==================================")
    try:
        datos = DAO.CRUDCliente.mostrartodos()
        for dato in datos:
            print(
                "ID:{} - RUN:{} - NOMBRE:{} - APELLIDO:{} - DIRECCION:{} - FONO:{} - CORREO:{} - MONTO CREDITO:{} - DEUDA:{} - TIPO:{} ".format(
                    dato[0], dato[1], dato[2], dato[3], dato[4], dato[5], dato[6], dato[7], dato[8], dato[9]))
            print("==================================")
    except Exception as e:
        ErrorHandler.manejar_error(e)


def mostraruno():
    os.system('cls')
    print("==================================")
    print("MUESTRA DE DATOS PARTICULAR")
    print("==================================")
    try:
        op = int(input("\nIngrese el valor del ID del cliente que desea mostrar: "))
        datos = DAO.CRUDCliente.consultarparticular(op)
        if datos is None:
            print("No se encontró ningún cliente con ese ID.")
        else:
            print("\n==================================")
            print("MUESTRA DATOS DEL CLIENTE")
            print("==================================")
            print("ID: {}".format(datos[0]))
            print("RUN: {}".format(datos[1]))
            print("NOMBRE: {}".format(datos[2]))
            print("APELLIDO: {}".format(datos[3]))
            print("DIRECCION: {}".format(datos[4]))
            print("FONO: {}".format(datos[5]))
            print("CORREO: {}".format(datos[6]))
            print("TIPO: {}".format(datos[9]))
            print("IDMONTO CREDITO: {}".format(datos[7]))
            print("DEUDA: {}".format(datos[8]))
            print("------------------------------------------")
            input("\n\npresione enter para continuar")
    except Exception as e:
        ErrorHandler.manejar_error(e)


def mostrarparcial():
    os.system('cls')
    print("==================================")
    print("MUESTRA PARCIALMENTE LOS CLIENTES")
    print("==================================")
    try:
        cant = int(input("\nIngrese la cantidad de clientes a mostrar: "))
        datos = DAO.CRUDCliente.consultaparcial(cant)
        for dato in datos:
            print(
                "ID:{} - RUN:{} - NOMBRE:{} - APELLIDO:{} - DIRECCION:{} - FONO:{} - CORREO:{} - MONTO CREDITO:{} - DEUDA:{} - TIPO:{} ".format(
                    dato[0], dato[1], dato[2], dato[3], dato[4], dato[5], dato[6], dato[7], dato[8], dato[9]))
            print("==================================")
        input("\n\npresione enter para continuar")
    except Exception as e:
        ErrorHandler.manejar_error(e)


def modificardatos():
    os.system('cls')
    listanuevos = []
    print("==================================")
    print("MODULO MODIFICAR CLIENTE")
    print("==================================")
    try:
        mostrartodo()
        mod = int(
            input("\nIngrese el valor del ID del cliente que desea modificar: "))
        datos = DAO.CRUDCliente.consultarparticular(mod)

        print("ID:{}".format(datos[0]))
        listanuevos.append(datos[0])
        print("RUN:{}".format(datos[1]))
        listanuevos.append(datos[1])

        opm = input(
            "Desea modificar el nombre : {} (SI/NO): ".format(datos[2]))

        if opm.lower() == "si":
            nombrenuevo = input("INGRESE NUEVO NOMBRE: ")
            listanuevos.append(nombrenuevo)
        else:
            listanuevos.append(datos[2])
        opm = input(
            "Desea modificar el apellido : {} (SI/NO): ".format(datos[3]))

        if opm.lower() == "si":
            apellidonuevo = input("INGRESE NUEVO APELLIDO: ")
            listanuevos.append(apellidonuevo)
        else:
            listanuevos.append(datos[3])
        opm = input(
            "Desea modificar la direccion : {} (SI/NO): ".format(datos[4]))

        if opm.lower() == "si":
            direccionnueva = input("INGRESE NUEVA DIRECCION: ")
            listanuevos.append(direccionnueva)
        else:
            listanuevos.append(datos[4])
        opm = input(
            "Desea modificar el telefono : {} (SI/NO): ".format(datos[5]))
        if opm.lower() == "si":
            fononuevo = int(input("INGRESE NUEVO TELEFONO: "))
            listanuevos.append(fononuevo)
        else:
            listanuevos.append(datos[5])
        opm = input(
            "Desea modificar el correo : {} (SI/NO): ".format(datos[6]))

        if opm.lower() == "si":
            correonuevo = input("INGRESE NUEVO CORREO: ")
            listanuevos.append(correonuevo)
        else:
            listanuevos.append(datos[6])
        opm = input("Desea modificar la deuda : {} (SI/NO): ".format(datos[8]))

        if opm.lower() == "si":
            deudanueva = int(input("INGRESE NUEVA DEUDA: "))
            listanuevos.append(deudanueva)
        else:
            listanuevos.append(datos[8])

        opm = input(
            "Desea modificar el monto de credito : {} (SI/NO): ".format(datos[7]))

        if opm.lower() == "si":
            montonuevo = int(input("INGRESE NUEVO MONTO DE CREDITO: "))
            listanuevos.append(montonuevo)
        else:
            listanuevos.append(datos[7])
        opm = input(
            "Desea modificar el tipo de cliente : {} (SI/NO): ".format(datos[9]))

        if opm.lower() == "si":
            # se recorre los tipos
            datos = DAO.CRUDCliente.mostrartipos()
            print("==================================")
            for dato in datos:
                print(
                    "CODIGO: {} - {}.".format(dato[0], dato[1]))
            print("==================================")
            tiponuevo = int(input("Ingrese el tipo : "))
            listanuevos.append(tiponuevo)
        else:
            listanuevos.append(datos[9])
        DAO.CRUDCliente.editar(listanuevos)
    except Exception as e:
        ErrorHandler.manejar_error(e)


def eliminardatos():
    os.system('cls')
    print("==================================")
    print("MODULO ELIMINAR CLIENTE")
    print("==================================")
    try:
        mostrartodo()
        elim = int(
            input("\nIngrese el valor del ID del cliente que desea eliminar: "))
        DAO.CRUDCliente.eliminar(elim)
    except Exception as e:
        ErrorHandler.manejar_error(e)


while True:
    menuprincipal()
    try:
        op = int(input("INGRESE OPCION: "))
        if op == 1:
            ingresardatos()
        elif op == 2:
            mostrar()
        elif op == 3:
            modificardatos()
        elif op == 4:
            eliminardatos()
        elif op == 5:
            op2 = input("Desea salir (SI/NO): ")
            if op2.lower() == "si":
                exit()
        else:
            print("OPCION FUERA DE RANGO")
    except Exception as e:
        ErrorHandler.manejar_error(e)
