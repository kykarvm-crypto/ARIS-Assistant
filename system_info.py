import psutil
import platform


class SystemInfo:


    def get_status(self):

        cpu = psutil.cpu_percent(
            interval=1
        )

        memory = psutil.virtual_memory()

        disk = psutil.disk_usage("C:\\")

        return f"""
    Состояние компьютера

    Процессор:
    {cpu} %

    Оперативная память:
    {round(memory.used / 1024**3, 1)} ГБ /
    {round(memory.total / 1024**3, 1)} ГБ

    Диск C:
    {round(disk.free / 1024**3, 1)} ГБ свободно

    Процессов:
    {len(psutil.pids())}
    """


    def get_system_info(self):

        return f"""
    Система:
    {platform.system()} {platform.release()}

    Процессор:
    {platform.processor()}

    Архитектура:
    {platform.machine()}
    """
    def get_full_status(self):

        import psutil
        import platform


        cpu = psutil.cpu_percent(
            interval=1
        )


        ram = psutil.virtual_memory()


        disk = psutil.disk_usage(
            "C:\\"
        )


        uptime = (
            psutil.boot_time()
        )


        return f"""
    🖥 ARIS PC INFO


    Система:
    {platform.system()} {platform.release()}


    Процессор:
    {platform.processor()}


    Загрузка CPU:
    {cpu}%


    Оперативная память:
    {ram.percent}%


    Всего RAM:
    {round(ram.total / 1024**3,1)} GB


    Диск C:

    Занято:
    {round(disk.used / 1024**3,1)} GB

    Свободно:
    {round(disk.free / 1024**3,1)} GB
    """