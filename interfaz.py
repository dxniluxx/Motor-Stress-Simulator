import tkinter as tk
from tkinter import ttk, messagebox
import csv
from motor_logic import read_once


ventana = tk.Tk()
ventana.title("Monitor Motor - GUI")
ventana.geometry("750x420")

frame = ttk.Frame(ventana)
frame.pack(fill='both', expand=True, padx=10, pady=10)

columns = ('timestamp', 'temp', 'vibr', 'status', 'message')
tree = ttk.Treeview(frame, columns=columns, show='headings')
tree.heading('timestamp', text='Timestamp')
tree.heading('temp', text='Temperatura (°C)')
tree.heading('vibr', text='Vibración (mm/s)')
tree.heading('status', text='Estado')
tree.heading('message', text='Mensaje')
tree.column('timestamp', width=150, anchor='center')
tree.column('temp', width=120, anchor='center')
tree.column('vibr', width=120, anchor='center')
tree.column('status', width=100, anchor='center')
tree.column('message', width=240, anchor='center')
tree.pack(side='left', fill='both', expand=True)

scroll = ttk.Scrollbar(frame, orient='vertical', command=tree.yview)
tree.configure(yscroll=scroll.set)
scroll.pack(side='right', fill='y')

control_frame = ttk.Frame(ventana)
control_frame.pack(fill='x', padx=10, pady=(0, 10))
start_btn = ttk.Button(control_frame, text='Iniciar', width=12)
stop_btn = ttk.Button(control_frame, text='Detener', width=12, state='disabled')
save_btn = ttk.Button(control_frame, text='Guardar CSV', width=12)
start_btn.pack(side='left', padx=5)
stop_btn.pack(side='left', padx=5)
save_btn.pack(side='left', padx=5)

monitoring = {'job': None}


def poll():
	r = read_once()
	status = 'ALERTA' if r['alert'] else 'NORMAL'
	tree.insert('', 0, values=(r['timestamp'], f"{r['temp']:.2f}", f"{r['vibr']:.2f}", status, r['message']))
	monitoring['job'] = ventana.after(5000, poll)


def start():
	start_btn['state'] = 'disabled'
	stop_btn['state'] = 'normal'
	poll()


def stop():
	if monitoring['job']:
		ventana.after_cancel(monitoring['job'])
		monitoring['job'] = None
	start_btn['state'] = 'normal'
	stop_btn['state'] = 'disabled'


def save_csv():
	try:
		rows = [tree.item(i)['values'] for i in tree.get_children()]
		if not rows:
			messagebox.showinfo("Guardar CSV", "No hay datos para guardar.")
			return
		with open('registro_motor.csv', 'w', newline='') as f:
			writer = csv.writer(f)
			writer.writerow(['timestamp', 'temp', 'vibr', 'status', 'message'])
			for row in reversed(rows):
				writer.writerow(row)
		messagebox.showinfo("Guardar CSV", "Datos guardados en registro_motor.csv")
	except Exception as e:
		messagebox.showerror("Error", str(e))


start_btn.config(command=start)
stop_btn.config(command=stop)
save_btn.config(command=save_csv)


ventana.mainloop()



