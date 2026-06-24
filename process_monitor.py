import psutil


class ProcessMonitor:

    def get_top_processes(self):

        processes = []

        for proc in psutil.process_iter(
            ["pid", "name", "memory_percent"]
        ):

            try:

                processes.append(
                    (
                        proc.info["name"],
                        proc.info["memory_percent"]
                    )
                )

            except:

                pass

        processes.sort(
            key=lambda x: x[1],
            reverse=True
        )

        result = "Топ процессов по памяти:\n\n"

        for name, mem in processes[:10]:

            result += (
                f"{name} - "
                f"{round(mem, 2)}%\n"
            )

        return result