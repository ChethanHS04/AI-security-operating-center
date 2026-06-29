import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  incidents: [],
  selectedIncident: null,
  loading: false,
  error: null,
  filter: {
    status: 'all',
    severity: 'all',
    searchTerm: '',
  },
  pagination: {
    page: 1,
    pageSize: 20,
    total: 0,
  },
};

const incidentSlice = createSlice({
  name: 'incidents',
  initialState,
  reducers: {
    fetchIncidentsStart: (state) => {
      state.loading = true;
      state.error = null;
    },
    fetchIncidentsSuccess: (state, action) => {
      state.loading = false;
      state.incidents = action.payload.incidents;
      state.pagination = action.payload.pagination;
    },
    fetchIncidentsFailure: (state, action) => {
      state.loading = false;
      state.error = action.payload;
    },
    selectIncident: (state, action) => {
      state.selectedIncident = action.payload;
    },
    updateIncident: (state, action) => {
      const index = state.incidents.findIndex(
        (incident) => incident.id === action.payload.id
      );
      if (index !== -1) {
        state.incidents[index] = action.payload;
      }
    },
    addIncident: (state, action) => {
      state.incidents.unshift(action.payload);
    },
    setFilter: (state, action) => {
      state.filter = { ...state.filter, ...action.payload };
    },
    setPagination: (state, action) => {
      state.pagination = { ...state.pagination, ...action.payload };
    },
    clearIncidents: (state) => {
      state.incidents = [];
      state.selectedIncident = null;
    },
  },
});

export const {
  fetchIncidentsStart,
  fetchIncidentsSuccess,
  fetchIncidentsFailure,
  selectIncident,
  updateIncident,
  addIncident,
  setFilter,
  setPagination,
  clearIncidents,
} = incidentSlice.actions;

export default incidentSlice.reducer;
