import syswatch_v1
import psutil
from datetime import datetime

def collecter_info_systeme():
    os = syswatch_v1.affichage_sys()
    info = {"OS" : os[0], "Version" : os[2][0], "Architecture" : os[3], "Hostname" : os[1]}
    return info

def collecter_cpu():
    cpu = syswatch_v1.affichage_cpu()
    info = {"Coeurs_phy" : cpu[0], "Coeurs_log" : cpu[1], "Utilisation" : cpu[2]}
    return info

def collecter_memoire():
    memoire = syswatch_v1.affichage_cpu()
    info = {"Total" : memoire[0], "Disponible" : memoire[2], "Pourcentage" : memoire[3]}
    return info

def collecter_disques():
    liste_disques =[]
    for partition in psutil.disk_partitions("/home"):
        try : 
            disk = partition.mountpoint
            disk_usage_total = psutil.disk_usage(disk).total
            disk_usage_used = psutil.disk_usage(disk).used
            disk_usage_percent = psutil.disk_usage(disk).percent
            info ={"/" : disk, "Total" : disk_usage_total, "Utilisation" : disk_usage_used, "Pourcentage" : disk_usage_percent}
            liste_disques.append(info)
        except PermissionError:
            pass
        except FileNotFoundError:
            pass
    return liste_disques

def collecter_tout():
    info_global ={"sys : " : collecter_info_systeme(), "cpu" : collecter_cpu(), "memoire" : collecter_memoire(), "disques" : collecter_disques(), "date" : datetime.now().timestamp() }
    print(info_global)
    return info_global