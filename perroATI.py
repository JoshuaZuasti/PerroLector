import pygame
from pygame.locals import *
import math
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np

DISPLAY_SIZE = (800, 600)
texture_perro = None
texture_periodico = None
texture_cesped = None
LIGHT_POS = [0.0, 10.0, 10.0, 0.0]
FLOOR_Y = -1.3

def lerp(start, end, t):
    return start + (end - start) * t

def shadow_matrix(light_pos, ground_plane):
    dot = light_pos[0]*ground_plane[0] + light_pos[1]*ground_plane[1] + \
          light_pos[2]*ground_plane[2] + light_pos[3]*ground_plane[3]

    shadow = np.identity(4, dtype=np.float32)
    shadow[0][0] = dot - light_pos[0] * ground_plane[0]
    shadow[1][0] = 0.0 - light_pos[0] * ground_plane[1]
    shadow[2][0] = 0.0 - light_pos[0] * ground_plane[2]
    shadow[3][0] = 0.0 - light_pos[0] * ground_plane[3]

    shadow[0][1] = 0.0 - light_pos[1] * ground_plane[0]
    shadow[1][1] = dot - light_pos[1] * ground_plane[1]
    shadow[2][1] = 0.0 - light_pos[1] * ground_plane[2]
    shadow[3][1] = 0.0 - light_pos[1] * ground_plane[3]

    shadow[0][2] = 0.0 - light_pos[2] * ground_plane[0]
    shadow[1][2] = 0.0 - light_pos[2] * ground_plane[1]
    shadow[2][2] = dot - light_pos[2] * ground_plane[2]
    shadow[3][2] = 0.0 - light_pos[2] * ground_plane[3]

    shadow[0][3] = 0.0 - light_pos[3] * ground_plane[0]
    shadow[1][3] = 0.0 - light_pos[3] * ground_plane[1]
    shadow[2][3] = 0.0 - light_pos[3] * ground_plane[2]
    shadow[3][3] = dot - light_pos[3] * ground_plane[3]
    return shadow

def draw_cube_textured(u1=0.0, v1=0.0, u2=1.0, v2=1.0):
    v = [
        (1,-1, 1), ( 1,-1, 1), ( 1, 1, 1), (-1, 1, 1),
        (-1,-1,-1), (-1, 1,-1), ( 1, 1,-1), ( 1,-1,-1),
        (-1, 1,-1), (-1, 1, 1), ( 1, 1, 1), ( 1, 1,-1),
        (-1,-1,-1), ( 1,-1,-1), ( 1,-1, 1), (-1,-1, 1),
        ( 1,-1,-1), ( 1, 1,-1), ( 1, 1, 1), ( 1,-1, 1),
        (-1,-1,-1), (-1,-1, 1), (-1, 1, 1), (-1, 1,-1)
    ]
    n = [
        ( 0, 0, 1), ( 0, 0, 1), ( 0, 0, 1), ( 0, 0, 1),
        ( 0, 0,-1), ( 0, 0,-1), ( 0, 0,-1), ( 0, 0,-1),
        ( 0, 1, 0), ( 0, 1, 0), ( 0, 1, 0), ( 0, 1, 0),
        ( 0,-1, 0), ( 0,-1, 0), ( 0,-1, 0), ( 0,-1, 0),
        ( 1, 0, 0), ( 1, 0, 0), ( 1, 0, 0), ( 1, 0, 0),
        (-1, 0, 0), (-1, 0, 0), (-1, 0, 0), (-1, 0, 0)
    ]
    t = [
        (u1, v1), (u2, v1), (u2, v2), (u1, v2),
        (u2, v1), (u2, v2), (u1, v2), (u1, v1),
        (u1, v2), (u1, v1), (u2, v1), (u2, v2),
        (u2, v2), (u1, v2), (u1, v1), (u2, v1),
        (u2, v1), (u2, v2), (u1, v2), (u1, v1),
        (u1, v1), (u2, v1), (u2, v2), (u1, v2)
    ]

    glBegin(GL_QUADS)
    for i in range(24):
        glNormal3fv(n[i])
        glTexCoord2fv(t[i])
        glVertex3fv(v[i])
    glEnd()

def draw_cube_rotated_uv():
    v = [
        (-1,-1, 1), ( 1,-1, 1), ( 1, 1, 1), (-1, 1, 1),
        (-1,-1,-1), (-1, 1,-1), ( 1, 1,-1), ( 1,-1,-1),
        (-1, 1,-1), (-1, 1, 1), ( 1, 1, 1), ( 1, 1,-1),
        (-1,-1,-1), ( 1,-1,-1), ( 1,-1, 1), (-1,-1, 1),
        ( 1,-1,-1), ( 1, 1,-1), ( 1, 1, 1), ( 1,-1, 1),
        (-1,-1,-1), (-1,-1, 1), (-1, 1, 1), (-1, 1,-1)
    ]
    n = [
        ( 0, 0, 1), ( 0, 0, 1), ( 0, 0, 1), ( 0, 0, 1),
        ( 0, 0,-1), ( 0, 0,-1), ( 0, 0,-1), ( 0, 0,-1),
        ( 0, 1, 0), ( 0, 1, 0), ( 0, 1, 0), ( 0, 1, 0),
        ( 0,-1, 0), ( 0,-1, 0), ( 0,-1, 0), ( 0,-1, 0),
        ( 1, 0, 0), ( 1, 0, 0), ( 1, 0, 0), ( 1, 0, 0),
        (-1, 0, 0), (-1, 0, 0), (-1, 0, 0), (-1, 0, 0)
    ]
    t = [
        (1, 0), (1, 1), (0, 1), (0, 0),
        (1, 0), (1, 1), (0, 1), (0, 0),
        (0, 1), (0, 0), (1, 0), (1, 1),
        (1, 1), (0, 1), (0, 0), (1, 0),
        (1, 0), (1, 1), (0, 1), (0, 0),
        (0, 0), (1, 0), (1, 1), (0, 1)
    ]
    glBegin(GL_QUADS)
    for i in range(24):
        glNormal3fv(n[i])
        glTexCoord2fv(t[i])
        glVertex3fv(v[i])
    glEnd()

def load_texture(filename):
    try:
        surface = pygame.image.load(filename)
        data = pygame.image.tostring(surface, 'RGBA', 1)
        width, height = surface.get_size()
        tex_id = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, tex_id)
        filter_mode = GL_NEAREST if 'minecraft' in filename else GL_LINEAR
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, filter_mode)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, filter_mode)
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, width, height, 0, GL_RGBA, GL_UNSIGNED_BYTE, data)
        return tex_id
    except:
        print(f"Error cargando textura: {filename}")
        return None

def draw_dog(t, angulo_cabeza, cola_anim, is_shadow=False):
    body_rot = lerp(-35, 0, t)
    body_y = lerp(-0.55, -0.50, t)
    body_x = lerp(0.0, -0.8, t)
    
    front_body_rot = lerp(-65, -15, t)
    front_body_x = lerp(0.65, -0.65, t)
    front_body_y = lerp(0.1, 0.5, t)
    
    head_x = lerp(1.65, -0.15, t)
    head_y = lerp(0.35, 1.4, t)
    
    cola_y = lerp(-0.65, -0.85, t)
    
    f_leg_rot_x = lerp(0, 90, t)
    f_leg_y = lerp(-1, 0.5, t)

    uv_fur = (0.30, 0.35, 0.45, 0.55)
    uv_face = (0.125, 0.625, 0.25, 0.75)

    if not is_shadow:
        glEnable(GL_TEXTURE_2D)
        if texture_perro: glBindTexture(GL_TEXTURE_2D, texture_perro)
        glColor3f(1.0, 1.0, 1.0)
    
    glPushMatrix()
    glTranslatef(body_x, body_y, 0.0)
    glRotatef(body_rot, 0, 0, 1)
    glScalef(0.45, 0.8, 0.5)
    draw_cube_textured(*uv_fur)
    glPopMatrix()

    glPushMatrix()
    glTranslatef((body_x)*0.6 - 1, cola_y*0.9, cola_anim*0.06)
    glRotatef(lerp(45, 65, t), cola_anim, cola_anim*0.05, 10)
    glScalef(0.15, 0.55, 0.15)
    draw_cube_textured(*uv_fur)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(front_body_x, front_body_y, 0.0)
    glRotatef(front_body_rot, 0, 0, 1)
    glScalef(0.65, 0.6, 0.6)
    draw_cube_textured(*uv_fur)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(head_x, head_y, 0.0)
    if t == 1:
        glRotatef(angulo_cabeza, 0, 1, 0)
    
    glPushMatrix()
    glScalef(0.3, 0.4, 0.5)
    draw_cube_textured(*uv_face)
    glPopMatrix()
    
    for z_dir in [1, -1]:
        glPushMatrix()
        glTranslatef(0, 0.5, 0.30 * z_dir)
        glScalef(0.05, 0.2, 0.2)
        draw_cube_textured(*uv_fur)
        glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0.4, -0.2, 0.0)
    glScalef(0.3, 0.2, 0.25)
    draw_cube_textured(*uv_fur)
    glPopMatrix()
    glPopMatrix()

    for z_offset in [0.25, -0.25]:
        glPushMatrix()
        glTranslatef((body_x)*0.6 + 0.6, -1.15, z_offset)
        glRotatef(90, 0, 0, 1)
        glScalef(0.15, 0.65, 0.15)
        draw_cube_textured(*uv_fur)
        glPopMatrix()

    for i, z_dir in enumerate([1, -1]):
        glPushMatrix()
        base_x = lerp(1.3, 0.65, t)
        base_z = lerp(0.45, 0.75, t)
        glTranslatef(base_x, f_leg_y + 0.2, base_z * z_dir)
        glRotatef(f_leg_rot_x, 6*-z_dir, 0, 10)
        glScalef(0.15, 0.75, 0.15)
        draw_cube_textured(*uv_fur)
        glPopMatrix()

    if not is_shadow:
        glDisable(GL_TEXTURE_2D)

def draw_newspaper(t, is_shadow=False):
    paper_x = lerp(1.6, 1.1, t)
    paper_y = lerp(-1.25, 0.35, t)

    if not is_shadow:
        glEnable(GL_TEXTURE_2D)
        if texture_periodico: glBindTexture(GL_TEXTURE_2D, texture_periodico)
        glMaterialfv(GL_FRONT, GL_EMISSION, [0.15, 0.15, 0.15, 1.0])
        glColor3f(1.0, 1.0, 1.0)
    
    glPushMatrix()
    glTranslatef(paper_x, paper_y, 0.0)
    rotacion = lerp(0, 90, t)
    rotacionb = lerp(76, 95, t)
    
    glRotatef(rotacionb*1.18, -20, -rotacion*0.2, rotacion*0.2)
    glScalef(1.4, 1.3, 0.05)
    
    draw_cube_rotated_uv()
    glPopMatrix()
    
    if not is_shadow:
        glMaterialfv(GL_FRONT, GL_EMISSION, [0.0, 0.0, 0.0, 1.0])
        glDisable(GL_TEXTURE_2D)

def draw_scene_objects(t, head, cola, is_shadow=False):
    draw_dog(t, head, cola, is_shadow)
    draw_newspaper(t, is_shadow)

def draw_floor():
    glEnable(GL_TEXTURE_2D)
    if texture_cesped: glBindTexture(GL_TEXTURE_2D, texture_cesped)
    glColor3f(1.0, 1.0, 1.0)
    
    glMaterialfv(GL_FRONT, GL_SPECULAR, [0.0, 0.0, 0.0, 1.0])
    
    glBegin(GL_QUADS)
    glNormal3f(0, 1, 0)
    glTexCoord2f(0, 0);   glVertex3f(-50, FLOOR_Y,  30)
    glTexCoord2f(10, 0);  glVertex3f( 50, FLOOR_Y,  30)
    glTexCoord2f(10, 10); glVertex3f( 50, FLOOR_Y, -30)
    glTexCoord2f(0, 10);  glVertex3f(-50, FLOOR_Y, -30)
    glEnd()
    glDisable(GL_TEXTURE_2D)

def initialize():
    pygame.init()
    pygame.display.set_mode(DISPLAY_SIZE, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Perro Minecraft Lector - Final")
    
    gluPerspective(55, (DISPLAY_SIZE[0] / DISPLAY_SIZE[1]), 0.5, 50.0)
    gluLookAt(-2, 3, -7,  0, 0, 0,  0, 1, 0)
    
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glLightfv(GL_LIGHT0, GL_POSITION, LIGHT_POS)
    glLightfv(GL_LIGHT0, GL_AMBIENT, [0.2, 0.2, 0.2, 1.0])
    glLightfv(GL_LIGHT0, GL_DIFFUSE, [1.0, 0.95, 0.8, 1.0])
    
    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT, GL_AMBIENT_AND_DIFFUSE)
    
    glClearColor(0.53, 0.81, 0.98, 1.0)

    global texture_perro, texture_periodico, texture_cesped
    texture_cesped = load_texture('cesped.jpg')
    texture_perro = load_texture('minecraft_dog.png')
    texture_periodico = load_texture('periodico.jpg')

def main():
    initialize()
    clock = pygame.time.Clock()
    running = True
    empezar = False
    animando = 0
    
    ground_plane = [0.0, 1.0, 0.0, -FLOOR_Y]
    shadow_mat = shadow_matrix(LIGHT_POS, ground_plane)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: running = False
                if event.key == pygame.K_SPACE and not empezar: empezar = True

        if not empezar: pygame.display.set_caption("ESPACIO para comenzar")
        else: pygame.display.set_caption("Perro Lector: Leyendo")

        tiempo_ms = pygame.time.get_ticks()
        head_anim = 5.0 * math.sin(tiempo_ms / 300.0)
        cola_anim = 5.0 * math.sin(tiempo_ms / 300.0)
        
        raw_val = math.sin(tiempo_ms * 0.0006)
        t_calc = (raw_val + 1) / 2
        
        if empezar and t_calc < 0.05: 
            animando = 1; empezar = False
        elif animando == 1 and t_calc > 0.99: 
            animando = 2
        
        current_t = 0 if animando == 0 else (t_calc if animando == 1 else 1)

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        
        draw_floor()

        glDisable(GL_LIGHTING)
        glDisable(GL_TEXTURE_2D)
        glDepthMask(GL_FALSE)
        
        glPushMatrix()
        glMultMatrixf(shadow_mat)
        glColor4f(0.0, 0.0, 0.0, 0.5)
        
        draw_scene_objects(current_t, head_anim, cola_anim, is_shadow=True)
        
        glPopMatrix()
        
        glDepthMask(GL_TRUE)
        glEnable(GL_LIGHTING)

        draw_scene_objects(current_t, head_anim, cola_anim, is_shadow=False)
        
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()