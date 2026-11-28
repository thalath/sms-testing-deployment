from flask import request, jsonify

def register_errorhandlers(app):

    @app.errorhandler(404)
    def handle_file_noe_found_error(error):
        return jsonify({
            "message": "This HTTP URL request not found, Please check spelling and try again.",
            "error": "file not found.",
            "status": 404,
            "path": request.path
        }), 404

    @app.errorhandler(405)
    def handle_error_method_not_allowed(error):
        return jsonify({
            "message": f"This HTTP URL request not allowed with {request.method} method.",
            "status": 405,
            "path": request.path,
            "error": "Method not allowed."
        }), 405

    @app.errorhandler(500)
    def handle_error_internal_server_accured(error):
        return jsonify({
            "message": f"This Server error accured: {str(error)}",
            "error": "Internal Server Error",
            "status": 500,
            "path": request.path
        }), 500

    @app.errorhandler(415)
    def handle_error_unsupport_type(error):
        return jsonify({
            "message": "This HTTP request URL was not support type.",
            "error": "unsupport media type",
            "status": 415
        }), 415

    @app.errorhandler(400)
    def handle_error_bad_json_payload_request(error):
        return jsonify({
            "message": "This json payload is not correct.",
            "error": "Bad request",
            "status": 400,
            "er_msg": str(error)
        }), 400
