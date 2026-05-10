# やること
# 画像に透かしを入れる tkinterを使って行う

# tkinterを使う
# 1	画像を入れる機能
# 2	テキストやロゴを画像に入れる機能
# 3	テキストやロゴを消す機能
# 4	テキストやロゴをマウスで動かせる機能

# 追加
# 1	画像を表示させる

# 疑問
# テキストやロゴをどうやって透かして表示するか


# テキスト
# 1	文字の内容を変更できるようにする
# 2	テキストで変更したら画像に表示してあるテキストも変更しているように



from tkinter import *
from tkinter import filedialog
from PIL import ImageTk,Image,ImageDraw,ImageFont

window = Tk()
window.geometry("500x500")
# original_img = Image.open('02.jpg')

#画像の大きさを整える
def resized_img_function(img,width_size,height_size):
    width,height = img.size

    max_width = width_size
    max_height= height_size

    ratio = min(max_width / width,max_height / height)
    new_width = int(width*ratio)
    new_height = int(height*ratio)

    resized_img = img.resize((new_width,new_height),Image.Resampling.LANCZOS)
    return resized_img


def display_image():

    #画像がでかいので縮小させて使う.その計算
    # width,height = original_img.size

    # max_width = 500
    # max_height= 500

    # ratio = min(max_width / width,max_height / height)
    # new_width = int(width*ratio)
    # new_height = int(height*ratio)

    # resized_img = original_img.resize((new_width,new_height),Image.Resampling.LANCZOS)

    resized_img = resized_img_function(original_img,500,500)
    
    img = ImageTk.PhotoImage(resized_img)
    panel = Label(window,image=img)
    panel.pack()


# d1 = ImageDraw.Draw(original_img)
# d1.text((65, 10), "Sample text", fill =(255, 0, 0),embedded_color='white')
# panel = Label(window,image=d1)

#画像の上に文字を書く
def writing_letter():
    # width,height = original_img.size

    # max_width = 500
    # max_height= 500

    # ratio = min(max_width / width,max_height / height)
    # new_width = int(width*ratio)
    # new_height = int(height*ratio)
    # resized_img = original_img.resize((new_width,new_height),Image.Resampling.LANCZOS)

    resized_img = resized_img_function(original_img,500,500)

    #Draw関数に入れるのはresize_img
    draw = ImageDraw.Draw(resized_img)
    font = ImageFont.truetype(
        "/System/Library/Fonts/ヒラギノ角ゴシック W4.ttc",
        50
    )

    draw.text((0,0),'hello',fill='red',font=font)
    tk_img = ImageTk.PhotoImage(resized_img)
    label = Label(window,image=tk_img)
    label.pack()



#ロゴを入れられるようにする
def insert_logo():
    background = Image.open('01.jpg')
    resized_background = resized_img_function(background,200,200)

    overlay = Image.open('02.jpg')
    resized_overlay = resized_img_function(overlay,200,200)

    resized_background.paste(resized_overlay,(0,0))


    tk_img = ImageTk.PhotoImage(resized_background)
    label = Label(window,image=tk_img)
    label.pack()


#テキスト、ロゴの透明度を変える
def change_transparent_to_img():
    #下のconvert('RGBA')は透明度の情報を追加している.Aがaplhaで透明度を調整する
    background = Image.open('01.jpg').convert('RGBA')
    resized_background = resized_img_function(background,500,500)

    resized_background.putalpha(100)
    tk_img = ImageTk.PhotoImage(resized_background)
    label = Label(window,image=tk_img)
    label.pack()



#tkinter uiづくり
# ------------------------------------------------------------------------------------
#tkinterで画像を入れ込む欄を作る。
#入れ込んでボタンを押したら、画像を表示した画面が出るようにする
#疑問、その画像はどうやって読み込まれる？例えばそのデバイスにない画像名を入れたらどうなる？ >　filedialogを使ってパソコン内ファイルを参照できるようにした

#ボタンをクリックしたら画像を開く
def open_image():
    file_path = filedialog.askopenfilename()

    if file_path == '':
        return
    
    img = Image.open(file_path)
    resized_img = resized_img_function(img,500,500)
    tk_img = ImageTk.PhotoImage(resized_img)

    image_label = Label(window,image=tk_img)
    image_label.image = tk_img
    image_label.pack()

def open_image_button():
    button = Button(window, text="画像を選択", command=open_image,width=10)
    button.pack()



#scaleから呼び出される関数
def change_transparnt(value):
    #copy_imgを作った。元画像を直接編集するのは良くないらしい
    copy_img = resized_background.copy()
    copy_img.putalpha(int(value))
    tk_img = ImageTk.PhotoImage(copy_img)
    label.config(image=tk_img)
    label.image = tk_img

def change_transparant_img_use_scale():
    scale_test = Scale(
        from_=0,
        to=255,
        orient=HORIZONTAL,
        command=change_transparnt
    )
    scale_test.pack()

    background = Image.open('02.jpg').convert('RGBA')
    resized_background = resized_img_function(background,500,500)

    #関数の外において置くことで、最初に画像を表示させる
    tk_img = ImageTk.PhotoImage(resized_background)
    label = Label(window)
    label.config(image=tk_img)
    label.image = tk_img
    label.pack()


# やること再整理
# 画面を2つ用意する
# 1つは画像、ロゴ、文字を表示させる

# 2つ目は編集するところ
# 2つ目のuiを具体的にいうと、画像を入れるところ、文字を入れる、文字の大きさを変える、文字の透明度を変える、文字の場所をb1 motionを使って変更する。
# 同様にロゴも入れられるようにする。ロゴは画像と同様にpcから探せるようにする。ロゴは画像の大きさの1/10で表示させる。


#画面を二つ
image_window = Toplevel(window)
image_window.title('image_window')

#編集用のuiを作る
label = Label(window,text='画像を入れてください')
label.pack()



window.mainloop()