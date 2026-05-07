from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from .models import db, MuscleGroup, Exercise, Workout, WorkoutExercise, WorkoutLog, Favorite

def get_muscle_groups():
    groups = MuscleGroup.query.all()
    return jsonify([{'id': g.id, 'name': g.name, 'photo_url': g.photo_url} for g in groups])

def get_exercises():
    muscle_id = request.args.get('muscle', type=int)
    query = Exercise.query
    if muscle_id:
        query = query.filter_by(muscle_group_id=muscle_id)
    exercises = query.all()
    return jsonify([{
        'id': e.id, 'name': e.name, 'difficulty': e.difficulty,
        'photo_url': e.photo_url, 'muscle_group_id': e.muscle_group_id,
        'description': e.description[:150]
    } for e in exercises])

def get_exercise(exercise_id):
    e = Exercise.query.get_or_404(exercise_id)
    return jsonify({
        'id': e.id, 'name': e.name, 'description': e.description,
        'technique': e.technique, 'photo_url': e.photo_url,
        'difficulty': e.difficulty, 'muscle_group_id': e.muscle_group_id
    })

@jwt_required()
def create_workout():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    name = data.get('name')
    exercises_data = data.get('exercises', [])
    if not name:
        return jsonify({'msg': 'Workout name required'}), 400
    workout = Workout(name=name, user_id=user_id)
    db.session.add(workout)
    db.session.flush()
    for idx, ex in enumerate(exercises_data):
        we = WorkoutExercise(
            workout_id=workout.id,
            exercise_id=ex['exercise_id'],
            sets=ex.get('sets', 3),
            reps=ex.get('reps', 10),
            weight=ex.get('weight'),
            order=idx
        )
        db.session.add(we)
    db.session.commit()
    return jsonify({'id': workout.id, 'msg': 'Workout created'}), 201

@jwt_required()
def get_my_workouts():
    user_id = int(get_jwt_identity())
    workouts = Workout.query.filter_by(user_id=user_id).order_by(Workout.created_at.desc()).all()
    return jsonify([{
        'id': w.id, 'name': w.name, 'created_at': w.created_at.isoformat()
    } for w in workouts])

@jwt_required()
def get_workout(workout_id):
    workout = Workout.query.get_or_404(workout_id)
    if int(get_jwt_identity()) != workout.user_id:
        return jsonify({'msg': 'Unauthorized'}), 403
    we_list = WorkoutExercise.query.filter_by(workout_id=workout.id).order_by(WorkoutExercise.order).all()
    exercises_detail = []
    for we in we_list:
        ex = we.exercise
        exercises_detail.append({
            'id': we.id,
            'exercise_id': ex.id,
            'name': ex.name,
            'photo_url': ex.photo_url,
            'sets': we.sets,
            'reps': we.reps,
            'weight': we.weight,
            'order': we.order
        })
    return jsonify({
        'id': workout.id,
        'name': workout.name,
        'exercises': exercises_detail
    })

@jwt_required()
def log_set(workout_exercise_id):
    user_id = int(get_jwt_identity())
    we = WorkoutExercise.query.get_or_404(workout_exercise_id)
    workout = we.workout
    if workout.user_id != user_id:
        return jsonify({'msg': 'Unauthorized'}), 403
    data = request.get_json()
    log = WorkoutLog(
        workout_exercise_id=we.id,
        set_number=data.get('set_number'),
        reps_done=data.get('reps_done'),
        weight_used=data.get('weight_used')
    )
    db.session.add(log)
    db.session.commit()
    return jsonify({'msg': 'Set logged'}), 201

# ---------- FAVORITES ----------
@jwt_required()
def add_favorite(exercise_id):
    user_id = int(get_jwt_identity())
    Exercise.query.get_or_404(exercise_id)
    existing = Favorite.query.filter_by(user_id=user_id, exercise_id=exercise_id).first()
    if existing:
        return jsonify({'msg': 'Already in favorites'}), 409
    fav = Favorite(user_id=user_id, exercise_id=exercise_id)
    db.session.add(fav)
    db.session.commit()
    return jsonify({'msg': 'Added to favorites'}), 201

@jwt_required()
def remove_favorite(exercise_id):
    user_id = int(get_jwt_identity())
    fav = Favorite.query.filter_by(user_id=user_id, exercise_id=exercise_id).first()
    if not fav:
        return jsonify({'msg': 'Not in favorites'}), 404
    db.session.delete(fav)
    db.session.commit()
    return jsonify({'msg': 'Removed from favorites'}), 200

@jwt_required()
def get_favorites():
    user_id = int(get_jwt_identity())
    favorites = Favorite.query.filter_by(user_id=user_id).all()
    exercises = [fav.exercise for fav in favorites]
    return jsonify([{
        'id': e.id, 'name': e.name, 'difficulty': e.difficulty,
        'photo_url': e.photo_url, 'muscle_group_id': e.muscle_group_id,
        'description': e.description[:150]
    } for e in exercises])