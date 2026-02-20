from .role_routes import role_bp
# luego agregas los demás
# from src.routes.pet_owner_routes import pet_owner_bp
# from src.routes.species_routes import species_bp
# ...

def apply_routes(app):
    app.register_blueprint(role_bp, url_prefix="/api/v1/roles")

    # futuros:
    # app.register_blueprint(pet_owner_bp, url_prefix="/api/v1/petOwners")
    # app.register_blueprint(species_bp, url_prefix="/api/v1/species")
