from customtkinter import *
import math

class InfoDialog(CTkToplevel):
    
    def __init__(self, master, title, message):

        super().__init__(master)

        self.title(title)
        center_window(self, 300, 150)

        self.transient(master)
        self.grab_set()
        self.lift()
        self.focus_force()

        CTkLabel(
            self,
            text=message,
            wraplength=260,
            justify="center"
        ).pack(pady=20)

        CTkButton(
            self,
            text="Tamam",
            corner_radius=32,
            fg_color = "transparent",
            hover_color = "#FF7F00",
            border_color="#FF7F00",
            border_width=2,
            command=self.destroy
        ).pack(pady=10)

def center_window(window, width, height):

    window.update_idletasks()

    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    window.geometry(f"{width}x{height}+{x}+{y}")

def parse_numbers(text: str):

    parts = text.replace(",", " ").split()
    if not parts:
        raise ValueError
    return [int(p) for p in parts]

def insertion_sort_inplace(arr, left=0, right=None):

    if right is None:
        right = len(arr) - 1
    for i in range(left + 1, right + 1):
        key = arr[i]
        j = i - 1
        while j >= left and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def merge_inplace_with_temp(arr, temp, left, mid, right):

    i, j, k = left, mid, left
    while i < mid and j < right:
        if arr[i] <= arr[j]:
            temp[k] = arr[i]
            i += 1
        else:
            temp[k] = arr[j]
            j += 1
        k += 1

    while i < mid:
        temp[k] = arr[i]
        i += 1
        k += 1

    while j < right:
        temp[k] = arr[j]
        j += 1
        k += 1

    for t in range(left, right):
        arr[t] = temp[t]
        
def bubble_sort_steps(arr):

    n = len(arr)
    for i in range(n):  
        swapped = False
        for j in range(0, n - i - 1):  
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        yield arr.copy()  
        if not swapped:
            break

def shell_sort_steps(arr):

    n = len(arr)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            tempv = arr[i]
            j = i
            while j >= gap and arr[j - gap] > tempv:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = tempv
        yield arr.copy() 
        gap //= 2

def merge_sort_steps(arr):

    n = len(arr)
    if n <= 1:
        return
    temp = [0] * n
    width = 1
    while width < n:
        left = 0
        while left < n:
            mid = min(left + width, n)
            right = min(left + 2 * width, n)
            if mid < right:
                merge_inplace_with_temp(arr, temp, left, mid, right)
                yield arr.copy()  
            left += 2 * width
        width *= 2

def quick_sort_steps(arr):

    stack = [(0, len(arr) - 1)]
    while stack:
        low, high = stack.pop()
        if low >= high:
            continue

        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        yield arr.copy()          

        p = i + 1
        stack.append((low, p - 1))
        stack.append((p + 1, high))

def fluxsort_steps(arr):

    n = len(arr)
    if n <= 1:
        return

    stack = [(0, n - 1)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue

        mid = (lo + hi) // 2
        pivot = sorted([arr[lo], arr[mid], arr[hi]])[1]

        lt, i, gt = lo, lo, hi
        while i <= gt:
            if arr[i] < pivot:
                arr[lt], arr[i] = arr[i], arr[lt]
                lt += 1
                i += 1
            elif arr[i] > pivot:
                arr[i], arr[gt] = arr[gt], arr[i]
                gt -= 1
            else:
                i += 1

        yield arr.copy()  

        stack.append((lo, lt - 1))
        stack.append((gt + 1, hi))

def heap_sort_steps(arr):
    def sift_down(n, i):

        while True:
            largest = i
            left = 2 * i + 1
            right = 2 * i + 2
            if left < n and arr[left] > arr[largest]:
                largest = left
            if right < n and arr[right] > arr[largest]:
                largest = right
            if largest == i:
                break
            arr[i], arr[largest] = arr[largest], arr[i]
            i = largest

    n = len(arr)
    if n <= 1:
        return

    for i in range(n // 2 - 1, -1, -1):
        sift_down(n, i)
        yield arr.copy() 

    for end in range(n - 1, 0, -1): 
        arr[0], arr[end] = arr[end], arr[0]
        sift_down(end, 0)
        yield arr.copy() 

def timsort_steps(arr):
    n = len(arr)
    if n <= 1:
        return

    MINRUN = 32
    temp = [0] * n

    for start in range(0, n, MINRUN):
        end = min(start + MINRUN - 1, n - 1)
        insertion_sort_inplace(arr, start, end)
        yield arr.copy()  

    size = MINRUN
    while size < n:
        for left in range(0, n, 2 * size):
            mid = min(left + size, n)
            right = min(left + 2 * size, n)
            if mid < right:
                merge_inplace_with_temp(arr, temp, left, mid, right)
                yield arr.copy()  
        size *= 2

def block_sort_steps(arr):

    n = len(arr)
    if n <= 1:
        return

    block_size = max(2, int(math.sqrt(n)))
    temp = [0] * n

    for start in range(0, n, block_size):
        end = min(start + block_size - 1, n - 1)
        insertion_sort_inplace(arr, start, end)
        yield arr.copy()

    size = block_size
    while size < n:
        for left in range(0, n, 2 * size):
            mid = min(left + size, n)
            right = min(left + 2 * size, n)
            if mid < right:
                merge_inplace_with_temp(arr, temp, left, mid, right)
                yield arr.copy()
        size *= 2

def cubesort_steps(arr):

    n = len(arr)
    if n <= 1:
        return

    mn, mx = min(arr), max(arr)
    if mn == mx:
        return

    k = max(1, int(round(n ** (1/3))))
    bucket_count = max(2, k ** 3)

    buckets = [[] for _ in range(bucket_count)]
    span = mx - mn + 1

    for x in arr:
        idx = int((x - mn) * bucket_count / span)
        if idx == bucket_count:
            idx -= 1
        buckets[idx].append(x)

    out = []
    for b in buckets:
        if b:
            b.sort()  
        out.extend(b)

        arr[:] = out + [None] * (n - len(out))

        yield [v for v in arr if v is not None]

    arr[:] = out
    yield arr.copy()

def smoothsort_steps(arr):

    n = len(arr)
    if n <= 1:
        return

    inversions = sum(1 for i in range(n - 1) if arr[i] > arr[i + 1])

    if inversions <= max(1, n // 10):
        for i in range(1, n):
            insertion_sort_inplace(arr, 0, i)
            yield arr.copy()
    else:
        for step in heap_sort_steps(arr):
            yield step

ALGORITHMS = {
    "Bubble Sort": bubble_sort_steps,
    "Shell Sort": shell_sort_steps,
    "Merge Sort": merge_sort_steps,
    "Quick Sort": quick_sort_steps,
    "Heap Sort": heap_sort_steps,
    "Timsort": timsort_steps,
    "Block Sort": block_sort_steps,
    "Cubesort": cubesort_steps,
    "Fluxsort": fluxsort_steps,
    "Smoothsort": smoothsort_steps,
}

class SortingWindow(CTkToplevel):

    def __init__(self, master, numbers):

        super().__init__(master)

        self.title("Adım Adım Algoritma Çalıştırma")
        center_window(self, 550, 550)

        self.transient(master)
        self.grab_set()
        self.lift()
        self.focus_force()

        self.original_array = numbers.copy()

        self.array = numbers.copy()
        self.generator = None
        self.step = 0
        self.selected_algo = None

        self.main_frame = CTkFrame(self, corner_radius=15)
        self.main_frame.pack(fill="both", expand=True, padx=15, pady=15)

        CTkLabel(
            self.main_frame,
            text="Algoritma seçiniz:",
            font=("Arial", 15, "bold"),
            text_color="#FF7F00"
        ).place(relx=0.5, rely=0.05, anchor=CENTER)

        self.algo_box = CTkComboBox(
            self.main_frame,
            values=list(ALGORITHMS.keys()),
            state="readonly",
            fg_color="#292929",
            border_color="#FF7F00",
            dropdown_fg_color="#292929",
            command=self.on_algo_selected
        )
        self.algo_box.place(relx=0.5, rely=0.12, anchor=CENTER)

        self.label_title = CTkLabel(
            self.main_frame,
            text="",
            font=("Arial", 18, "bold"),
            text_color="#FF7F00"
        )
        self.label_title.place(relx=0.5, rely=0.2, anchor=CENTER)

        self.step_label = CTkLabel(
            self.main_frame,
            text="Adım: 0",
            font=("Arial", 14, "bold")
        )
        self.step_label.place(relx=0.5, rely=0.25, anchor=CENTER)

        self.textbox = CTkTextbox(
            self.main_frame,
            width=320,
            height=280,
            corner_radius=10
        )
        self.textbox.place(relx=0.5, rely=0.55, anchor=CENTER)
        
        self.btn_next = CTkButton(
            self.main_frame,
            text="Devam Et",
            corner_radius=32,
            fg_color="transparent",
            border_width=2,
            border_color="#FF7F00",
            hover_color="#FF7F00",
            command=self.next_step
        )
        self.btn_next.place(relx=0.5, rely=0.92, anchor=CENTER)

        self.show_array(self.array)

    def reset_sort(self):

        self.generator = None
        self.step = 0

        self.array = self.original_array.copy()

        self.step_label.configure(text="Adım: 0")
        self.label_title.configure(text="")

        self.show_array(self.array)
    

    def on_algo_selected(self, algo_name):

        self.reset_sort()

        self.selected_algo = algo_name
        self.generator = ALGORITHMS[algo_name](self.array)
        self.step = 0

        self.label_title.configure(text=algo_name)
        self.step_label.configure(text="Adım: 0")
        self.show_array(self.array)

    def show_array(self, arr):

        self.textbox.configure(state="normal")
        self.textbox.delete("1.0", "end")

        for x in arr:
            self.textbox.insert("end", f"{x}\n")

        self.textbox.configure(state="disabled")

    def next_step(self):

        if self.generator is None:
            InfoDialog(self, "Uyarı", "Lütfen önce bir algoritma seçiniz.")
            return

        try:
            arr = next(self.generator)
            self.show_array(arr)
            self.step += 1
            self.step_label.configure(text=f"Adım: {self.step}")
        except StopIteration:
            InfoDialog(
                self,
                "Bitti",
                f"Sıralama tamamlandı.\nToplam adım: {self.step}"
            )
            self.generator = None

def goTo_Sorting():

    try:
        count = int(entry_count.get())
        numbers = list(map(int, entry_numbers.get().replace(",", " ").split()))
    except ValueError:
        InfoDialog(root, "Hata", f"Lütfen geçerli değerler giriniz")
        return

    if int(entry_count.get()) < 1:
        InfoDialog(root, "Hata","Sayı adedi 0'dan büyük olmalıdır.")
        return

    if len(numbers) != count:
        InfoDialog(root, "Hata","Sayı adedi ile girilen sayı sayısı uyuşmuyor.")
        return

    SortingWindow(root, numbers)

root = CTk()

set_appearance_mode("dark")

root.title("Sıralama Algoritmaları")
center_window(root, 400, 300)

labelBaslik = CTkLabel(
    master=root,
    text="Sıralama Algoritmaları",
    font=("Arial", 20, "bold"),
    text_color="#FF7F00"
)
labelBaslik.place(relx=0.5, rely=0.1, anchor=CENTER)

labelAdet = CTkLabel(
    master=root,
    text="Kaç adet sayı olacak?",
    font=("Arial", 15, "bold"),
    text_color="#FF7F00"
)
labelAdet.place(relx=0.5, rely=0.25, anchor=CENTER)

entry_count = CTkEntry(
    master=root,
    placeholder_text ="Örn : 8",
    width=100,
    text_color="#FF7F00"
)
entry_count.place(relx=0.5, rely=0.35, anchor=CENTER)

labelSayi = CTkLabel(
    master=root,
    text="Sayıları giriniz (virgül veya boşluk):",
    font=("Arial", 15, "bold"),
    text_color="#FF7F00"
)
labelSayi.place(relx=0.5, rely=0.55, anchor=CENTER)

entry_numbers = CTkEntry(
    master=root,
    placeholder_text ="Örn : 35,23,12 veya 35 23 12 şeklinde",
    width=300,
    text_color="#FF7F00"
)
entry_numbers.place(relx=0.5, rely=0.65, anchor=CENTER)


btnSirala=CTkButton(
    master=root,
    text="İlerle",
    corner_radius=32,
    fg_color = "transparent",
    hover_color = "#FF7F00",
    border_color="#FF7F00",
    border_width=2,
    command=goTo_Sorting
)
btnSirala.place(relx=0.5, rely=0.85, anchor=CENTER)

root.mainloop()