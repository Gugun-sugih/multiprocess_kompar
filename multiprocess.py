import multiprocessing
import time

# Simulasi tugas dengan beban kerja berbeda
def worker_task(task_id, workload):
    print(f"[Task {task_id}] Mulai dengan beban: {workload} detik")
    time.sleep(workload)
    print(f"[Task {task_id}] Selesai!")

if __name__ == "__main__":
    # Beban kerja tidak merata (Uneven)
    tasks = [5, 2, 8, 1] 
    processes = []

    start_time = time.time()
    
    # Static Distribution: Memasukkan task ke proses secara manual
    for i, workload in enumerate(tasks):
        p = multiprocessing.Process(target=worker_task, args=(i, workload))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    end_time = time.time()
    print(f"\n--- Ideal Distribution reached in {end_time - start_time:.2f} seconds ---")