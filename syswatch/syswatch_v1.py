import platform
import psutil

def affichage_sys():
    system = platform.system()
    version = platform.version()
    arch = platform.architecture()
    machine = platform.machine()
    ver_py = platform.python_version()
    # print(f"OS :{system}\n"
    #       f"Version : {version}\n"
    #       f"Architecture : {arch}\n"
    #       f"Hostname : {machine}\n"
    #       f"Python : {ver_py}\n")
    return system,version,arch,machine,ver_py

def affichage_cpu():
    memory_total = psutil.virtual_memory().total/1024**3
    memory_dispo = psutil.virtual_memory().available/1024**3
    memory_percent = psutil.virtual_memory().percent/1024**3
    cpu_count = psutil.cpu_count()
    cpu_count_log = psutil.cpu_count(logical=True)
    cpu_percent = psutil.cpu_percent()
    # print(f"Coeurs physique : {cpu_count}\n"
    #       f"Coeurs logiques : {cpu_count_log}\n"
    #       f"Utilisation : {cpu_percent}\n"
    #       f"Total : {memory_total}\n"
    #       f"Disponible : {memory_dispo}\n"
    #       f"Utilisation : {memory_percent}\n")
    return cpu_count,cpu_count_log,cpu_percent,memory_total,memory_dispo,memory_percent

def affichage_disk():
    for partition in psutil.disk_partitions("/home"):
        try : 
            disk = partition.mountpoint
            disk_usage_total = psutil.disk_usage(disk).total
            disk_usage_used = psutil.disk_usage(disk).used
            disk_usage_percent = psutil.disk_usage(disk).percent
            # print(f"/home : {disk} \n"
            #     f"total : {disk_usage_total} \n"
            #     f"Used : {disk_usage_used} \n"
            #     f"Pourcentage : {disk_usage_percent} \n")
        except PermissionError:
            pass
        except FileNotFoundError:
            pass
    
if __name__ == "__main__" :
    affichage_sys()
    affichage_cpu()
    affichage_disk()

