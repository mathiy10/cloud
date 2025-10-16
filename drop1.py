import tkinter as tk
from tkinter import filedialog, messagebox
import dropbox, os

TOKEN = "sl.u.AGCo879cUB587_AjLiNvNKpAIKdxgYHBGkjz70A5IpkWvtgVjFBMslEqEQjhD0zhpfg_LLfyKCkp8e6V9YAcEmsrblHRG0_5LEuGbIS7ZL2vlrLhQ1BOZQE7ecx4XQw0mC-kli7myAmFzUmI3671L18aVBwSyAem80GVlQGLBAnsTJIktCTp0IsvI3RRplUFiToxdSBVpd-ncCZdHFZumRPb0wE0s0l7d4RhoKgO6QfmyUez9CWr5AO_61ZaNhyyq4nyBJ03zvPj5HJ6zWTlB8G7GAXsFqSNb2IxU9vp5_D8__TQpHZR2Ft4xMB1JZMktNt-W4SkV-Ngyq7Md3_S1iuIrN-pgyLVuChyXELH9qeGgTeIk9H8ygz2gTZkIaP6XaufIreME9Bfb0KuwDtDm3zjgRhJR5iw29wiub96CCu57Hig0MVkmRXX8HvDm94VMbyn3Xzdld1QfAWXcFXdJMOdHMp2isatRDBfFoloZ3lJlNxPUL1D6QuNp2Nx_Itub5I3TPfQ0K_Gw019yiNynbJcCuaYVSJj45b8Ex9Aeab2s2jS28IH5DSi_ZKji_mOdnZ42HRUm1VVKZV8KtMTlAS2Vs3JWnZF89d_Lker-alGHnaB-IUoY5pqUwUVTvQ5U59i28HQiZXntXo2uJvIH_2wi9jQvJpwugA1li2npB9wzai4Oga6B9jGgwY5R9yYuy5bMg8K0ll8Nsd80cDj2mkpc92SFxjojMg_xWWGLx2YNyTBRTHW_sW71JoredunRsVPNRwDsUjPanI8Y3zZ-qPN_nfUK0qceQIrpPHkeEwd4rLLHszpzkK0WFY5eFZFjMHK61N7HtC3m09Br3TJNC2Y4yoMuE33aikx5ZKb7FPyid24FY-mvcd9bP7dWIHcJowHdg7wrphRqvLUhho1aMgzuDwcFXswRmH_vRvFaIio53us3WPPlLsxH1DXP22c_l5OaxiaDcWvy9CUfhT092cdeDJc2_L--r3D0jgUOrWEFh-2ifDzDged-6IsvNbAG3GGRCdkrlKijn5k_30sxeQ1_gQxuZFt2WHo6o8ew_U5OEGRwNEdO7FWri0An4t9Xc1AA6PY8ePDUVxVLe9P-o7vfsBKKoPTRLp0645tlnj_D5P0py0_0pHy2ssJiKMtyhnHxm6kwawpiSRlU3OZKCUBZTRHJE_6Tkky-NFYsV_Yi7XldtGV-O7saZGvrArBe7bRJtJXI48wNY_3Il2WEwQqlN63NxyyOesYvzi6tU9imyPKMFhVI5rd2YxLT1KUUUSK-vSaZLsBgaBZyQdOA5T2Qfzch79gaIdQGufZhcGo9ka2KUL4gGjVJpO0Y0UytSnJyVLLz320oHiTQpP8jNQBKyOGL_LLPVdHVRTtxmpUSrRyJ7dSi0nuUcBsS5KX1Dq5Of4O52gQ4M8gatzXVRAJSLxUWEZB-nuQY8YqM4fP-LJB00wZRuXRiNQgyCB7B3oYntkuTn0A9w_LoMW-1tPk"

dbx = dropbox.Dropbox(TOKEN)

def upload():
    file = filedialog.askopenfilename(title="Select file")
    if not file:  return
    dropbox_path = "/" + os.path.basename(file)
    try:
        with open(file, "rb") as f:
            dbx.files_upload(f.read(), dropbox_path, mode=dropbox.files.WriteMode.overwrite)
        messagebox.showinfo("Success", f"Uploaded: {os.path.basename(file)}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def download():
    file_name = entry.get().strip()
    if not file_name:
        messagebox.showwarning("Input Needed", "Enter Dropbox file name.")
        return
    if not file_name.startswith("/"):
        file_name = "/" + file_name
    save_path = filedialog.asksaveasfilename(initialfile=os.path.basename(file_name))
    if not save_path:
        return
    try:
        dbx.files_download_to_file(save_path, file_name)
        messagebox.showinfo("Success", f"Downloaded: {os.path.basename(file_name)}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk()
root.title("Dropbox Uploader")
root.geometry("300x160")
root.resizable(False, False)

tk.Label(root, text="Dropbox File Uploader", font=("Arial", 12, "bold")).pack(pady=5)
tk.Button(root, text="Upload File", command=upload, width=20).pack(pady=8)
tk.Label(root, text="Enter file name to download:").pack()
entry = tk.Entry(root, width=25)
entry.pack(pady=5)
tk.Button(root, text="Download File", command=download, width=20).pack(pady=8)

root.mainloop()
