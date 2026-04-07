import numpy as np

def bankers_algorithm():
    # Inisialisasi data berdasarkan tabel di atas
    processes = ["P0", "P1", "P2", "P3", "P4"]
    available = np.array([3, 3, 2])
    
    max_res = np.array([[7, 5, 3], [3, 2, 2], [9, 0, 2], [2, 2, 2], [4, 3, 3]])
    allocation = np.array([[0, 1, 0], [2, 0, 0], [3, 0, 2], [2, 1, 1], [0, 0, 2]])

    # STEP 1: Menghitung Matriks Need
    need = max_res - allocation
    
    work = np.copy(available)
    finish = [False] * len(processes)
    safe_sequence = []

    print("--- MEMULAI PROSES PENGECEKAN SAFETY ---")
    
    while len(safe_sequence) < len(processes):
        found_process = False
        for i in range(len(processes)):
            if not finish[i]:
                # STEP 2: Kondisi Kelayakan (Need <= Work)
                if all(need[i] <= work):
                    print(f"> {processes[i]} layak dieksekusi.")
                    
                    # STEP 3: Reclaiming Resource
                    work += allocation[i]
                    finish[i] = True
                    safe_sequence.append(processes[i])
                    found_process = True
                    print(f"  Resource dilepas. Work saat ini: {work}")
        
        if not found_process:
            break

    # HASIL AKHIR
    if len(safe_sequence) == len(processes):
        print(f"\nHASIL: Sistem SAFE. Urutan: {' -> '.join(safe_sequence)}")
    else:
        print("\nHASIL: Sistem UNSAFE (Deadlock).")

bankers_algorithm()