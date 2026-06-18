# -*- coding: utf-8 -*-
"""
Created on Thu Aug  8 09:30:06 2024

@author: Owner
"""
import pygame
import random
from pygame.math import Vector2

#色の設定
LightGrey = (211,211,211)
DarkGray = (169,169,169)

#プレイヤーを表示する関数
def player_block(screen,x,y):
    pygame.draw.rect(screen,(255,255,255),pygame.Rect(x,y,50,50))

#敵を表示する関数
def enemy_block(screen,x,y):
    pygame.draw.rect(screen,(255,0,0),pygame.Rect(x,y,50,50))

#味方の攻撃を管理する関数
def attack_ball(screen,x_ball,y_ball,all_balls):
    vect_ball_position = Vector2(x_ball,y_ball)
    all_balls.append(vect_ball_position)

#味方の攻撃を表示する関数
def attack_ball_draw(screen,x_ball,y_ball):
    pygame.draw.circle(screen,(255,255,255), (x_ball,y_ball), 10)

#ボタンを表示する関数
def draw_button(screen,color_1,color_2,width,height,x,y,message):
    font_button = pygame.font.Font(None,36)
    mouse_position = pygame.mouse.get_pos()
    mouse_input = pygame.mouse.get_pressed()
    button_position = pygame.Rect(x,y,width,height)
    
    pygame.draw.rect(screen,color_1,button_position)
    if button_position.collidepoint(mouse_position):
        pygame.draw.rect(screen,color_2,button_position)
        if mouse_input[0] == 1:
            return True
        else:
            pygame.draw.rect(screen,color_2,button_position)
    text_surf = font_button.render(message,True, (0,0,0))
    text_rect = text_surf.get_rect(center = button_position.center)
    screen.blit(text_surf,text_rect)


#攻撃を表示する範囲の関数
def attack_range(rect_x,rect_y,rect_wide,rect_high,circle_x,circle_y,radious):
    if rect_x < circle_x and (rect_x + rect_wide) > circle_x:
        type_col = 'x_collision'
    elif rect_y < circle_y and (rect_y + rect_high) < circle_y:
        type_col = 'y_collision'
    else:
        type_col = True
    return type_col

#敵を動かす関数
def move_enemy(_enemy_vect):
    get_random_attack = random.randint(1,1000)
    #乱数が１から１６の間だと敵が移動
    if get_random_attack == 1:
        _enemy_vect += (10,0)
    elif get_random_attack == 2:
        _enemy_vect -= (10,0)
    elif get_random_attack == 3:
        _enemy_vect += (0,10)
    elif get_random_attack == 4:
        _enemy_vect -= (0,10)
    elif get_random_attack == 5:
        _enemy_vect += (10,10)
    elif get_random_attack == 6:
        _enemy_vect -= (10,10)
    elif get_random_attack == 7:
        _enemy_vect += (-10,10)
    elif get_random_attack == 8:
        _enemy_vect -= (-10,10)
    elif get_random_attack == 9:
        _enemy_vect += (20,0)
    elif get_random_attack == 10:
        _enemy_vect -= (20,0)
    elif get_random_attack == 11:
        _enemy_vect += (0,20)
    elif get_random_attack == 12:
        _enemy_vect -= (0,20)
    elif get_random_attack == 13:
        _enemy_vect += (20,20)
    elif get_random_attack == 14:
        _enemy_vect -= (20,20)
    elif get_random_attack == 15:
        _enemy_vect += (-20,20)
    elif get_random_attack == 16:
        _enemy_vect -= (-20,20)

    #敵の位置の範囲の設定
    _enemy_vect.x = max(0, min(_enemy_vect.x, 750))
    _enemy_vect.y = max(0, min(_enemy_vect.y, 550))

#新しい敵を作成する関数
def enemy_counts(enemy_listss):
    enemy_x = random.randint(0,750)
    enemy_y = random.randint(0,200)
    enemy_listss.append(Vector2(enemy_x,enemy_y))

#スタート画面を表示する関数
def start_screen():
    pygame.init()
    screen = pygame.display.set_mode((800,600))     #解像度の設定
    font_start_text = pygame.font.Font(None,100)    #フォントの設定
    start_text = font_start_text.render('Shooting Game',True,(0,0,0))   #テキストの設定
    screen.fill((125,125,125))
    running = True
    while running:
        #screen.blit(background_image,(0,0))
        screen.blit(start_text,(135, 145))              #テキストの表示
        change_screen = draw_button(screen,LightGrey,DarkGray,150,50,320,370,'START')   #Startボタンの作成
        quit_screen = draw_button(screen,LightGrey,DarkGray,150,50,320,440,'EXIT')      #Exitボタンの作成
        for event in pygame.event.get():
            #ボタンが押されたときの処理
            if  change_screen == True:
                return 1
            else:
                #キーが押された時の処理
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:          #キーが押された時の処理
                        if event.key == pygame.K_ESCAPE:    #エスケープが押された場合
                            running = False
                        elif event.key == pygame.K_RETURN:  #エンターが押された場合
                            return 1
                elif quit_screen == True:                   #閉じるボタンが押された場合
                    running = False
        pygame.display.update()
    pygame.quit()

#ゲームオーバー時の画面を表示する関数
def Game_Over_screen():
    pygame.init()
    screen = pygame.display.set_mode((800,600))
    font_Game_Over_text = pygame.font.Font(None,100)
    Game_Over_text = font_Game_Over_text.render('Game Over',True,(0,0,0))
    screen.fill((125,125,125))
    running = True
    while running:
        screen.blit(Game_Over_text,(200,100))
        change_screen = draw_button(screen,LightGrey,DarkGray,150,50,320,370,'HOME')
        for event in pygame.event.get():
            #キーが押された時の処理
            if event.type == pygame.QUIT:
                return 0
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return 0
                elif event.key == pygame.K_RETURN:
                    return 1
            elif change_screen == True: #ボタンが押された時の処理
                return 1
        pygame.display.update()
    pygame.quit()

#ステージナンバーを表示する画面の関数
def Stage_Name_screen(Stage_Number):
    pygame.init()
    screen = pygame.display.set_mode((800,600))         #画面の設定
    font_Stage_Name_text = pygame.font.Font(None,100)   #フォントの設定
    #ステージナンバーの表示するテキストの設定
    Stage_Number_text = font_Stage_Name_text.render('STAGE {}'.format(Stage_Number),True,(0,0,0))
    #画面の背景色の設定
    screen.fill((125,125,125))
    running = True
    while running:
        change_screen = draw_button(screen,LightGrey,DarkGray,150,50,320,370,'NEXT')    #NEXTボタンの作成
        screen.blit(Stage_Number_text,(245,100))    #ボタンを表示
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:           #閉じるボタンが押された場合の処理
                return 0
            #キーが押された時の処理
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:    #エスケープキーが押された場合
                    return 0
                elif event.key == pygame.K_RETURN:  #エンターが押された場合
                    return 1
                elif event.key == pygame.K_SPACE:
                    return 1
            elif change_screen == True:             #ボタンが押された場合の処理
                return 1
        pygame.display.update()
    pygame.quit()
                
#ゲーム画面を表示する関数
def game_screen(enemy_count):
    pygame.init()
    #画面の設定
    screen = pygame.display.set_mode((800,600),pygame.DOUBLEBUF)
    clock = pygame.time.Clock()
    
    running = True

    vect_position = Vector2(350,450)        #プレイヤーの初期位置の設定
    vect_speed = Vector2(3,3)               #プレイヤーのスピードの設定
    
    vect_ball_speed = Vector2(0,10)         #攻撃のスピード
    vect_enemy_ball_speed = Vector2(0,1)    #敵の攻撃のスピード
    
    balls = []                          #プレイヤーの攻撃を管理するリスト
    enemy_balls = []                    #敵の攻撃を管理するリスト

    enemy_list = []                     #敵を管理するリスト

    player = True
    FPS = 120                           #FPSの設定
    
    for enemy_num in range(enemy_count):
        enemy_counts(enemy_list)           #敵を作成する関数へリストを渡す
    while running:
        screen.fill((0,0,0))                #画面の色の設定
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            keys = pygame.key.get_pressed()
            if event.type == pygame.QUIT:       #閉じるボタンが押された時の処理
                return 0
            #キーが押された場合の処理
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:    #エスケープキーが押された場合
                    return 0
                elif event.key == pygame.K_SPACE:   #スペースキーが押された場合
                    attack_ball(screen, vect_position.x+25, vect_position.y, balls) #攻撃の関数へ
        #プレイヤーの移動の処理  
        if keys[pygame.K_a]:
                vect_position.x -= vect_speed.x
        elif keys[pygame.K_d]:
                vect_position.x += vect_speed.x
        elif keys[pygame.K_w]:
                vect_position.y -= vect_speed.y
        elif keys[pygame.K_s]:
                vect_position.y += vect_speed.y
        #プレイヤーの位置の範囲
        vect_position.x = max(0, min(vect_position.x, 750))
        vect_position.y = max(0, min(vect_position.y, 550))
        
        #攻撃されたボールを移動させる処理
        for ball_pos in balls:
            if ball_pos.y <= 0:
                balls.remove(ball_pos)      #攻撃されたボールが画面外にある場合の処理
            ball_pos -= vect_ball_speed
            attack_ball_draw(screen,ball_pos.x, ball_pos.y) #攻撃の際のボールを作る関数へ
            
            #敵リストから順に敵を取り出し敵の位置から当たり判定のチェック
            for enemy_lis in enemy_list:
                #ボールが敵オブジェクト内か判断
                if attack_range(enemy_lis.x, enemy_lis.y, 50, 50, ball_pos.x, ball_pos.y, 10) == 'x_collision':
                        if ball_pos.y - 10 <= enemy_lis.y+40 and ball_pos.y - 10 >= enemy_lis.y-50:
                            if ball_pos in balls:                   #ボールがボールリストに存在するか
                                balls.remove(ball_pos)              #ボールをリストから除外
                            enemy_list.remove(enemy_lis)            #敵をリストから除外


        for enemy_lis in enemy_list:
            move_enemy(enemy_lis)
            enemy_block(screen, enemy_lis.x, enemy_lis.y)
        if player == True:      #もしプレイヤーがTrueなら表示
            player_block(screen,vect_position.x,vect_position.y)
        
        for enemy_attack in enemy_list:
            get_random_number = random.randint(1, 100)#攻撃頻度(通常100)
            if get_random_number == 1:
                attack_ball(screen, enemy_attack.x+25, enemy_attack.y+50, enemy_balls)
        #敵のボールリストから順に取り出し位置を更新してから画面外のものを除外
        for enemy_ball_pos in enemy_balls:              #敵のボールを順に取り出す
            enemy_ball_pos += vect_enemy_ball_speed     #ボールの位置を更新する
            attack_ball_draw(screen,enemy_ball_pos.x, enemy_ball_pos.y)     #新しい位置でボールを描画
            if enemy_ball_pos.y >= 800:                                     #画面外にある場合
                enemy_balls.remove(enemy_ball_pos)                          #リストからボールを除外
            
            #もし敵のボールがプレイヤーオブジェクト内の場合
            if enemy_ball_pos.x + 10 >= vect_position.x and enemy_ball_pos.x - 10 <= vect_position.x+50 and enemy_ball_pos.y >= vect_position.y and enemy_ball_pos.y <= vect_position.y+50:
                player = False          #プレイヤーを非表示に
                return 1                #ゲームオーバースクリーンの表示
        if len(enemy_list) == 0:        #敵を倒し切った場合
            return 2                    #次のステージ画面へ

        pygame.display.update()         #画面の更新
        clock.tick(FPS)
    pygame.quit()

#変数の設定
loop = True
while loop ==True:
    screen_number = start_screen()                  #ホーム画面
    if screen_number == 1:
        for i in range(100):                        #100ステージ繰り返す
            stage_name = Stage_Name_screen(i+1)     #ステージスタート画面へ
            if stage_name == 0:                     #もしスタート画面が返した値の判断
                 break                              #0が帰ってきた場合終了
            elif stage_name == 1:                   #1が帰ってきた場合
                game = game_screen(i+1)             #ゲーム画面へ
                if game == 0:                       #ゲーム画面終了時0が帰ってきた場合終了
                    break
                elif game == 1:                     #1が帰ってきた場合
                    if Game_Over_screen() == 0:     #ゲームオーバースクリーン
                        break                       #0の場合終了
                        loop = False
                    else:
                        break
    else:
        loop = False                                #プログラムの実行終了