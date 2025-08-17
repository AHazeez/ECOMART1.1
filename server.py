from flask import Flask, request, jsonify, send_file, render_template_string
from flask_cors import CORS
import os
import json
import time
import random
from datetime import datetime, timedelta
import threading

app = Flask(__name__)
CORS(app)

# Global variables for detection status
detection_status = {}
detection_results = {}

@app.route('/')
def index():
    """Serve the main index.html file"""
    with open('index.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/forest-detection')
def forest_detection():
    """Serve the forest detection index1.html file"""
    with open('index1.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/test-navigation')
def test_navigation():
    """Serve the navigation test page"""
    with open('test_navigation.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/download-app')
def download_app():
    """Download the APK file"""
    try:
        apk_path = 'app-release.apk'
        if os.path.exists(apk_path):
            return send_file(apk_path, as_attachment=True, download_name='EcoSmart-app.apk')
        else:
            return jsonify({'error': 'APK file not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/v1/detect', methods=['POST'])
def start_detection():
    """Start forest fire detection"""
    try:
        data = request.get_json()
        
        # Generate a unique request ID
        request_id = f"detection_{int(time.time())}_{random.randint(1000, 9999)}"
        
        # Store detection parameters
        detection_status[request_id] = {
            'status': 'processing',
            'progress': 0.0,
            'message': 'Initializing detection...',
            'start_time': datetime.now().isoformat(),
            'params': data
        }
        
        # Start background processing
        thread = threading.Thread(target=process_detection, args=(request_id, data))
        thread.daemon = True
        thread.start()
        
        return jsonify({
            'request_id': request_id,
            'status': 'started',
            'message': 'Detection started successfully'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/v1/status/<request_id>')
def get_detection_status(request_id):
    """Get detection status"""
    if request_id not in detection_status:
        return jsonify({'error': 'Request ID not found'}), 404
    
    return jsonify(detection_status[request_id])

@app.route('/api/v1/results/<request_id>')
def get_detection_results(request_id):
    """Get detection results"""
    if request_id not in detection_results:
        return jsonify({'error': 'Results not found'}), 404
    
    return jsonify(detection_results[request_id])

@app.route('/api/v1/smart-bins')
def get_smart_bins():
    """Get nearby smart bins"""
    # Mock data for smart bins
    bins = [
        {
            'id': 1,
            'name': 'Smart Bin - Central Park',
            'location': 'Central Park, Bengaluru',
            'coordinates': [12.9716, 77.5946],
            'status': 'available',
            'capacity': 85,
            'last_emptied': '2 hours ago',
            'rewards_multiplier': 1.2
        },
        {
            'id': 2,
            'name': 'Smart Bin - Malleshwaram',
            'location': 'Malleshwaram, Bengaluru',
            'coordinates': [13.0067, 77.5611],
            'status': 'full',
            'capacity': 98,
            'last_emptied': '5 hours ago',
            'rewards_multiplier': 1.0
        },
        {
            'id': 3,
            'name': 'Smart Bin - Indiranagar',
            'location': 'Indiranagar, Bengaluru',
            'coordinates': [12.9789, 77.5917],
            'status': 'available',
            'capacity': 45,
            'last_emptied': '1 hour ago',
            'rewards_multiplier': 1.5
        }
    ]
    
    return jsonify({'bins': bins})

@app.route('/api/v1/user/profile')
def get_user_profile():
    """Get user profile and stats"""
    profile = {
        'user_id': 'user_12345',
        'name': 'Eco Warrior',
        'email': 'user@ecosmart.com',
        'total_coins': 1247,
        'total_rewards': 42800,
        'bins_used': 47,
        'carbon_offset': 23.5,
        'rank': 'Gold',
        'join_date': '2024-01-15'
    }
    
    return jsonify(profile)

@app.route('/api/v1/scan-qr', methods=['POST'])
def scan_qr_code():
    """Process QR code scan"""
    try:
        data = request.get_json()
        qr_data = data.get('qr_data', '')
        
        # Mock QR processing
        if 'bin_' in qr_data:
            bin_id = qr_data.split('_')[1]
            coins_earned = random.randint(10, 50)
            
            return jsonify({
                'success': True,
                'bin_id': bin_id,
                'coins_earned': coins_earned,
                'message': f'Successfully scanned! Earned {coins_earned} coins.',
                'bin_status': 'available',
                'capacity': random.randint(30, 90)
            })
        else:
            return jsonify({'error': 'Invalid QR code'}), 400
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def process_detection(request_id, params):
    """Background processing for forest fire detection"""
    try:
        # Simulate processing steps
        steps = [
            ('Initializing satellite data...', 0.1),
            ('Downloading imagery...', 0.2),
            ('Processing multispectral data...', 0.4),
            ('Applying fire detection algorithms...', 0.6),
            ('Analyzing vegetation indices...', 0.8),
            ('Generating final report...', 0.95),
            ('Detection completed!', 1.0)
        ]
        
        for message, progress in steps:
            detection_status[request_id]['message'] = message
            detection_status[request_id]['progress'] = progress
            time.sleep(random.uniform(1, 3))  # Simulate processing time
        
        # Generate mock results
        mock_detections = generate_mock_detections(params)
        
        # Store results
        detection_results[request_id] = {
            'detections': mock_detections,
            'summary': {
                'total_events': len(mock_detections),
                'total_area_ha': sum(d['area_ha'] for d in mock_detections),
                'mean_confidence': sum(d['confidence'] for d in mock_detections) / len(mock_detections) if mock_detections else 0,
                'largest_event_ha': max(d['area_ha'] for d in mock_detections) if mock_detections else 0
            },
            'metadata': {
                'processing_time': random.uniform(15, 45),
                'satellite_used': params.get('satellite', 'sentinel2'),
                'cloud_cover': params.get('max_cloud_cover', 40)
            }
        }
        
        # Update status
        detection_status[request_id]['status'] = 'completed'
        detection_status[request_id]['progress'] = 1.0
        detection_status[request_id]['message'] = 'Detection completed successfully!'
        
    except Exception as e:
        detection_status[request_id]['status'] = 'failed'
        detection_status[request_id]['message'] = f'Detection failed: {str(e)}'

def generate_mock_detections(params):
    """Generate mock fire detection results"""
    num_detections = random.randint(0, 5)
    detections = []
    
    for i in range(num_detections):
        detection = {
            'id': f"fire_{i+1}",
            'area_ha': random.uniform(5, 150),
            'confidence': random.uniform(0.7, 0.98),
            'location': f"Location {i+1}",
            'geometry': {
                'type': 'Polygon',
                'coordinates': [[
                    [random.uniform(-124, -114), random.uniform(32, 42)],
                    [random.uniform(-124, -114), random.uniform(32, 42)],
                    [random.uniform(-124, -114), random.uniform(32, 42)],
                    [random.uniform(-124, -114), random.uniform(32, 42)]
                ]]
            },
            'indices': {
                'nbr_mean': random.uniform(-0.8, 0.2),
                'dnbr_mean': random.uniform(0.1, 0.9)
            }
        }
        detections.append(detection)
    
    return detections

@app.route('/api/v1/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })

if __name__ == '__main__':
    print("🚀 Starting EcoSmart Ecosystem Backend Server...")
    print("📱 APK Download: http://localhost:8000/download-app")
    print("🌐 Main App: http://localhost:8000/")
    print("🌳 Forest Detection: http://localhost:8000/forest-detection")
    print("🧪 Test Navigation: http://localhost:8000/test-navigation")
    print("🔧 API Health: http://localhost:8000/api/v1/health")
    
    app.run(host='0.0.0.0', port=8000, debug=True)
