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
    resized_img = resized_img_function(original_img,500,500)
    img = ImageTk.PhotoImage(resized_img)
    panel = Label(window,image=img)
    panel.pack()

#画像の上に文字を書く
def writing_letter():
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
# def change_transparnt(value):
#     #copy_imgを作った。元画像を直接編集するのは良くないらしい
#     copy_img = resized_background.copy()
#     copy_img.putalpha(int(value))
#     tk_img = ImageTk.PhotoImage(copy_img)
#     label.config(image=tk_img)
#     label.image = tk_img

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


# -------------------------------------------------------------------------------
# やること再整理
# 画面を2つ用意する
# 1つは画像、ロゴ、文字を表示させる

# 2つ目は編集するところ
# 2つ目のuiを具体的にいうと、画像を入れるところ、文字を入れる、文字の大きさを変える、文字の透明度を変える、文字の場所をb1 motionを使って変更する。
# 同様にロゴも入れられるようにする。ロゴは画像と同様にpcから探せるようにする。ロゴは画像の大きさの1/10で表示させる。


#編集用のuiを作る
label = Label(window,text='画像を入れてください')
label.pack()

#画面を二つ
image_window = Toplevel(window)
image_window.title('image_window')


#画像を表示

#元画像
tk_img = None
#テキストとロゴを入れるところ
overlay_img = None
#合成する　表示用の役割
display_img = None
def open_image():
    global resized_img
    global image_label
    global tk_img
    global overlay_img
    file_path = filedialog.askopenfilename()

    if file_path == '':
        return
    
    #convert('RGBA')入れる理由。合成するときに同じRGBAじゃないとできないから
    img = Image.open(file_path).convert('RGBA')
    resized_img = resized_img_function(img,500,500)

    #コピーしたのはdisplay_imageが表示用の役割を担っているから。また、元画像はいじらない
    display_image = resized_img.copy()
    tk_img = ImageTk.PhotoImage(display_image)
    image_label = Label(image_window,image=tk_img)
    image_label.image = tk_img
    image_label.pack()

    overlay_img = Image.new('RGBA',resized_img.size,(0,0,0,0))
    #ImageTk.PhotoImageにすると後からテキストやロゴを挿入できない
    # overlay_img= ImageTk.PhotoImage(overlay_img_new)
    # overlay_label = Label(image_window,image=overlay_img)
    # overlay_label.image = overlay_img
    # overlay_label.pack()


button = Button(window, text="画像を選択", command=open_image,width=10)
button.pack()

#合成用funcition
def composite():
    #なぜresized_imgでtk_imgじゃないのか疑問
    display_img = resized_img.copy()

    #合成
    display_img.alpha_composite(
        overlay_img,
    )

    tk_img = ImageTk.PhotoImage(display_img)
    image_label.config(image=tk_img)
    image_label.image = tk_img
    # label = Label(image_window,image=tk_img)
    # label.pack()


#文字を入れられるようにする
label_text = Label(window,text='透かし文字を入れてください')
label_text.pack()

entry_text = Entry(window)
entry_text.pack()

def watermark_insert_text():
    '''文字をoverlayに追加する'''
    watermark_text = entry_text.get()

    #Draw(resized_img)では元画像に直接書いているのでoverlayに書く
    draw = ImageDraw.Draw(overlay_img)
    font = ImageFont.truetype(
        "/System/Library/Fonts/ヒラギノ角ゴシック W4.ttc",
        50
    )
    #redを(255,0,0,100)
    draw.text((0,0),watermark_text,fill=(255,0,0,scale_test.get()),font=font)
    #合成
    composite()

    #この下必要ないかもしれないoverlayに入れるだけで表示はしないから
    #overlayに入れる
    # tk_img = ImageTk.PhotoImage(overlay_img)

    # label_insert = Label(image_window,image=tk_img)
    # label_insert.config(image=tk_img)
    # label_insert.image = tk_img

    # image_label.config(image=tk_img)
    # image_label.image = tk_img
    # image_label.pack()

    print(watermark_text)

button_text = Button(window,text='テキスト入力',command=watermark_insert_text)
button_text.pack()

label_logo = Label(window,text='透かしロゴを入れてください')
label_logo.pack()


#logoを入れられるようにする
def watermark_insert_logo():
    '''ロゴをoverlayに入れる'''
    #この下いらない。overlay_imgは使うのではなく挿入するもの
    #overlayにした
    # background = overlay_img
    file_path = filedialog.askopenfilename()

    if file_path == '':
        return
    
    img = Image.open(file_path)
    resized_img_ovelay = resized_img_function(img,20,20)

    overlay_img.paste(resized_img_ovelay,(0,0))
    composite()

    # tk_img = ImageTk.PhotoImage(background)
    # image_label.config(image=tk_img)
    # image_label.image = tk_img
    # image_label.pack()

    # tk_img = ImageTk.PhotoImage(background)
    # label = Label(window,image=tk_img)
    # label.pack()

button_overay = Button(window, text="画像を選択", command=watermark_insert_logo,width=10)
button_overay.pack()



#透明度を変える
# def change_transparnt(value):
#     #copy_imgを作った。元画像を直接編集するのは良くないらしい
#     # copy_img = resized_img.copy()
#     overlay_img.putalpha(int(value))
#     composite()

#     # tk_img = ImageTk.PhotoImage(copy_img)

#     # image_label.config(image=tk_img)
#     # image_label.image = tk_img
#     # image_label.pack()
#     # label.config(image=tk_img)
#     # label.image = tk_img



scale_test = Scale(
    from_=0,
    to=255,
    orient=HORIZONTAL,
)
scale_test.pack()

    # background = Image.open('02.jpg').convert('RGBA')
    # resized_background = resized_img_function(background,500,500)

    # #関数の外において置くことで、最初に画像を表示させる
    # tk_img = ImageTk.PhotoImage(resized_background)
    # label = Label(window)
    # label.config(image=tk_img)
    # label.image = tk_img
    # label.pack()


#透かしは別のレイヤーで表示させたい。レイヤーを後から組み合わせて表示させたい




window.mainloop()