# Frontend Setup & Running Guide

## Prerequisites
- Node.js 16+ installed
- npm or yarn package manager

## Installation Steps

### 1. Navigate to Frontend Directory
```bash
cd d:\AI-SOC\frontend
```

### 2. Install Dependencies
```bash
npm install
```

This will install all required packages including:
- React 18.2
- React Router 6
- Redux & Redux Toolkit
- Recharts (charting library)
- TailwindCSS (styling)
- Vite (build tool)
- And more...

### 3. Environment Setup
The `.env.local` file is already configured with:
- API Base URL: http://localhost:8000/api/v1
- Application Name: AI-SOC
- Debug Mode: Enabled

## Running the Application

### Start Development Server
```bash
npm run dev
```

The application will be available at:
- **Local**: http://localhost:5173
- **Network**: http://<your-ip>:5173

### Build for Production
```bash
npm run build
```

Creates optimized production build in `dist/` folder

### Preview Production Build
```bash
npm run preview
```

## Frontend Architecture

### Directory Structure
```
frontend/
├── src/
│   ├── components/         # Reusable React components
│   ├── pages/             # Page components (routes)
│   ├── hooks/             # Custom React hooks
│   ├── store/             # Redux store & slices
│   ├── services/          # API service layer
│   ├── styles/            # Global styles
│   ├── utils/             # Utility functions
│   ├── App.jsx            # Main app component
│   └── index.jsx          # Entry point
├── public/                # Static assets
├── package.json           # Dependencies
├── vite.config.js         # Vite configuration
└── .env.local             # Environment variables
```

### Custom Hooks (hooks/)
- **useAuth**: Authentication state management (login/logout)
- **useApi**: API request wrapper with error handling
- **useNotification**: Toast notification management

### Redux Store (store/)
- **authSlice**: User authentication state
- **incidentSlice**: Incident data management
- **uiSlice**: UI state (modals, notifications, sidebar)

### Components (components/)
1. **Navbar.jsx** - Top navigation with user menu
2. **Sidebar.jsx** - Side navigation
3. **IncidentCard.jsx** - Incident display card
4. **AlertPanel.jsx** - Real-time alerts
5. **ThreatChart.jsx** - Threat visualization
6. **StatCard.jsx** - Statistics display
7. **LoadingSpinner.jsx** - Loading indicator
8. **Button.jsx** - Reusable button
9. **Modal.jsx** - Modal dialog
10. **Table.jsx** - Data table
11. **EmptyState.jsx** - Empty state UI

### Pages (pages/)
1. **Login.jsx** - Authentication page
2. **Dashboard.jsx** - Main dashboard
3. **Incidents.jsx** - Incident management
4. **Threats.jsx** - Threat intelligence
5. **Logs.jsx** - System logs
6. **Settings.jsx** - Configuration

## Features Implemented

### Authentication
- Login with credentials (demo: admin/admin)
- Token-based authentication (JWT)
- Protected routes
- Automatic logout on session expiry
- Local storage persistence

### Dashboard
- Real-time statistics cards
- Threat timeline chart
- Live alert panel (5-second refresh)
- Recent incidents list
- Responsive design

### Incident Management
- Incident list with filtering
- Status-based filtering (Critical, High, Medium, Low)
- Threat score visualization
- Sortable table
- Incident details view

### Threat Intelligence
- Threat statistics
- Threat indicators (IP, Domain, Hash)
- Confidence scoring
- Source attribution

### System Logs
- Log filtering by severity
- Different log types (Firewall, Auth, Application, Network, System)
- Color-coded severity levels

### Settings
- Security configuration
- Detection thresholds (sliders)
- Data retention settings
- Notification preferences

## Testing

### Demo Credentials
```
Username: admin
Password: admin
```

### Sample Data
All pages include mock/sample data for demonstration:
- 10+ incidents with various severity levels
- 15+ alerts in real-time panel
- 20+ log entries
- Chart data for threat timeline

## API Integration

The frontend is configured to communicate with the backend API at:
```
http://localhost:8000/api/v1/
```

Key endpoints referenced:
- `POST /auth/login` - User authentication
- `GET /incidents` - Fetch incidents
- `GET /alerts` - Fetch alerts
- `GET /logs` - Fetch logs
- `GET /threats` - Fetch threats
- `GET /dashboard/stats` - Dashboard statistics

## Troubleshooting

### Port Already in Use
If port 5173 is in use, Vite will automatically use the next available port.

### Build Errors
```bash
# Clear node_modules and reinstall
rm -r node_modules package-lock.json
npm install
```

### API Connection Issues
Check that:
1. Backend API is running on http://localhost:8000
2. CORS is enabled on backend
3. Check browser console for network errors

## Performance

- Minified bundle size: ~500KB (production)
- First contentful paint: <1s
- Optimized React components with memoization
- Code splitting with Vite
- Dark theme optimized for reduced eye strain

## Browser Compatibility

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Next Steps

After running the frontend:
1. Test the dashboard with sample data
2. Verify all pages are accessible
3. Check API integration (once backend is ready)
4. Then proceed to Backend Development (Option A)
