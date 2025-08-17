# EcoSmart Ecosystem

A comprehensive waste management and environmental protection platform featuring AI-powered smart bins, forest fire detection, and a mobile app ecosystem.

## 🌟 Features

- **Smart Bin Management**: IoT-enabled waste bins with QR code generation
- **Forest Fire Detection**: AI-powered satellite monitoring system
- **Mobile App**: QR scanning, rewards system, and real-time tracking
- **Reward System**: Earn coins for eco-friendly behavior
- **Real-time Analytics**: Track environmental impact and earnings

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project files**
   ```
   # Make sure you have these files in your project directory:
   - server.py
   - requirements.txt
   - index.html
   - index1.html
   - app-release.apk
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the backend server**
   ```bash
   python server.py
   ```

4. **Access the applications**
   - Main App: http://localhost:8000/
   - Forest Detection: http://localhost:8000/forest-detection
   - APK Download: http://localhost:8000/download-app

## 📱 APK Download

The mobile app APK file (`app-release.apk`) is automatically served by the backend server. Users can download it by:

1. Clicking the "Download App" button on the main page
2. Clicking the "Download APK" button in the app section
3. Directly accessing http://localhost:8000/download-app

## 🔧 Backend API Endpoints

### Core Endpoints
- `GET /` - Main application (index.html)
- `GET /forest-detection` - Forest detection system (index1.html)
- `GET /download-app` - Download APK file

### API v1 Endpoints
- `POST /api/v1/detect` - Start forest fire detection
- `GET /api/v1/status/<request_id>` - Get detection status
- `GET /api/v1/results/<request_id>` - Get detection results
- `GET /api/v1/smart-bins` - Get nearby smart bins
- `GET /api/v1/user/profile` - Get user profile
- `POST /api/v1/scan-qr` - Process QR code scan
- `GET /api/v1/health` - Health check

## 🌐 Frontend Applications

### Main Application (index.html)
- **Smart Bin Locator**: Find nearby smart bins with real-time status
- **Mobile App Download**: Direct APK download functionality
- **Features Showcase**: Comprehensive ecosystem overview
- **Backend Integration**: Real-time data from API endpoints

### Forest Detection System (index1.html)
- **Satellite Monitoring**: Real-time forest fire detection
- **Interactive Maps**: Leaflet-based mapping interface
- **Detection Controls**: Configurable monitoring parameters
- **Results Dashboard**: Comprehensive fire event analysis

## 🛠️ Development

### Project Structure
```
Eco_smart_Ecosystem/
├── server.py              # Flask backend server
├── requirements.txt       # Python dependencies
├── index.html            # Main application
├── index1.html           # Forest detection system
├── app-release.apk       # Mobile app APK
└── README.md             # This file
```

### Backend Features
- **Flask Server**: Lightweight Python web framework
- **CORS Support**: Cross-origin resource sharing enabled
- **Background Processing**: Asynchronous detection processing
- **Mock Data Generation**: Realistic simulation data
- **File Serving**: Direct APK file download

### Frontend Features
- **Responsive Design**: Mobile-first approach
- **Modern UI**: Beautiful animations and transitions
- **Real-time Updates**: Live data from backend APIs
- **Interactive Elements**: Hover effects and user feedback

## 🔒 Security Features

- **Input Validation**: Server-side parameter validation
- **Error Handling**: Comprehensive error management
- **CORS Configuration**: Secure cross-origin requests
- **File Type Validation**: Safe APK file serving

## 📊 Data Flow

1. **User Interaction**: Frontend sends requests to backend
2. **API Processing**: Backend processes requests and generates responses
3. **Data Updates**: Frontend receives and displays updated information
4. **Real-time Sync**: Continuous data synchronization between systems

## 🚀 Deployment

### Local Development
```bash
python server.py
```

### Production Deployment
1. Use a production WSGI server (e.g., Gunicorn)
2. Set up reverse proxy (e.g., Nginx)
3. Configure environment variables
4. Enable HTTPS for secure connections

### Docker Deployment (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "server.py"]
```

## 🧪 Testing

### API Testing
- Health check: `GET /api/v1/health`
- Smart bins: `GET /api/v1/smart-bins`
- User profile: `GET /api/v1/user/profile`

### Frontend Testing
- Open browser developer tools
- Check console for any JavaScript errors
- Verify API calls in Network tab
- Test responsive design on different screen sizes

## 🐛 Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Find process using port 8000
   netstat -ano | findstr :8000
   # Kill the process
   taskkill /PID <process_id> /F
   ```

2. **APK File Not Found**
   - Ensure `app-release.apk` exists in project directory
   - Check file permissions
   - Verify file path in server.py

3. **CORS Errors**
   - Backend server must be running
   - Check browser console for CORS messages
   - Verify API endpoint URLs

4. **Python Dependencies**
   ```bash
   # Reinstall dependencies
   pip uninstall -r requirements.txt
   pip install -r requirements.txt
   ```

## 📈 Performance Optimization

- **Lazy Loading**: Images and heavy content loaded on demand
- **Caching**: Browser caching for static assets
- **Compression**: Gzip compression for API responses
- **Background Processing**: Non-blocking detection operations

## 🔮 Future Enhancements

- **User Authentication**: Login and registration system
- **Database Integration**: Persistent data storage
- **Real-time Notifications**: Push notifications for events
- **Advanced Analytics**: Machine learning insights
- **Mobile App Backend**: Native app API endpoints

## 📞 Support

For technical support or questions:
- Check the troubleshooting section above
- Review browser console for error messages
- Verify backend server is running
- Ensure all files are in the correct directory

## 📄 License

This project is developed for educational and demonstration purposes.

---

**EcoSmart Ecosystem** - Building a sustainable future together! 🌱♻️
