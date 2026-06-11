#!/usr/bin/env python3
"""
BizLaunch AI - AI-Powered Business Proposal Generator
Main Flask Application

Author: Ghostthiam23
Date: June 2026
"""

import os
from flask import Flask, render_template
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize SQLAlchemy
db = SQLAlchemy()

# Initialize LoginManager
login_manager = LoginManager()


def create_app(config_name=None):
    """
    Application factory function
    Creates and configures the Flask application
    
    Args:
        config_name (str): Configuration environment (development, production, testing)
    
    Returns:
        Flask: Configured Flask application instance
    """
    
    # Create Flask app instance
    app = Flask(__name__,
                template_folder='templates',
                static_folder='static')
    
    # Load configuration
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    
    from config import config
    app.config.from_object(config.get(config_name, config['development']))
    
    # Verify required environment variables
    if not app.config.get('OPENAI_API_KEY'):
        print("⚠️  Warning: OPENAI_API_KEY not set in .env file")
    
    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    
    # Import models
    from models.user import User
    from models.proposal import Proposal
    
    # Setup user loader for Flask-Login
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    # Register blueprints (route modules)
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.proposal import proposal_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(proposal_bp)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors"""
        return render_template('404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors"""
        db.session.rollback()
        return render_template('500.html'), 500
    
    @app.errorhandler(403)
    def forbidden(error):
        """Handle 403 errors"""
        return render_template('403.html'), 403
    
    # Context processors
    @app.context_processor
    def inject_user():
        """Inject user object into all templates"""
        from flask_login import current_user
        return dict(current_user=current_user)
    
    # Shell context for flask shell
    @app.shell_context_processor
    def make_shell_context():
        """Add models to flask shell context"""
        return {'db': db, 'User': User, 'Proposal': Proposal}
    
    return app


if __name__ == '__main__':
    # Create application
    app = create_app()
    
    # Run development server
    print("""
    ╔═══════════════════════════════════════════════════════════════════════════╗
    ║          BizLaunch AI - Starting Application Server                       ║
    ║                   Flask Development Server                                ║
    ╠═══════════════════════════════════════════════════════════════════════════╣
    ║  🚀 Server running at: http://localhost:5000                              ║
    ║  📝 Documentation: https://github.com/Ghostthiam23/bizlaunch-ai           ║
    ║  ⚙️  Environment: %s                                 ║
    ║  🔒 Debug Mode: %s                                 ║
    ╚═══════════════════════════════════════════════════════════════════════════╝
    """ % (app.config['FLASK_ENV'], app.debug))
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=app.config['DEBUG'],
        use_reloader=True
    )
