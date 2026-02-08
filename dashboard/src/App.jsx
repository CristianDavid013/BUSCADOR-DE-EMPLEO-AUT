import { useState, useEffect } from 'react';
import { LayoutDashboard, Mail, FileText, CheckCircle, AlertCircle, RefreshCw, Smartphone, Languages, Code } from 'lucide-react';

function App() {
  const [activeTab, setActiveTab] = useState('vacantes');
  const [vacantes, setVacantes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const [filterRole, setFilterRole] = useState('All');
  const [filterRegion, setFilterRegion] = useState('All');

  const fetchData = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await fetch('/data.json');
      if (!response.ok) {
        throw new Error('No se pudieron cargar los datos (asegúrate de haber ejecutado el script Python)');
      }
      const data = await response.json();

      // Validar que data sea un array
      if (!Array.isArray(data)) {
        throw new Error('El formato de datos no es válido (se esperaba un array)');
      }

      // Map keys from Python script
      const formattedData = data.map(item => ({
        id: item.id,
        title: item.titulo || 'Sin Título',
        company: item.empresa || 'Empresa Confidencial',
        type: item.modalidad || 'No especificado',
        languages: item.idiomas || [],
        date: new Date().toLocaleDateString(), // Add current date as fallback
        match: item.match,
        url: item.url,
        // Nuevos campos
        category: item.category || 'Other',
        region: item.region || 'Other'
      }));

      setVacantes(formattedData);
    } catch (err) {
      console.error(err);
      setError(err.message);
      // Fallback to empty or keep previous
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const refreshData = () => {
    fetchData();
  };

  // Lógica de filtrado en el cliente
  const filteredVacantes = vacantes.filter(job => {
    // Filtro por Rol
    const roleMatch = filterRole === 'All' ? true : job.category === filterRole;

    // Filtro por Región
    let regionMatch = true;
    if (filterRegion === 'All') {
      regionMatch = true;
    } else if (filterRegion === 'LATAM') {
      regionMatch = job.region === 'LATAM' || job.region === 'Global';
    } else if (filterRegion === 'Global') {
      regionMatch = job.region === 'Global';
    }

    return roleMatch && regionMatch;
  });

  return (
    <div className="flex h-screen bg-background text-text overflow-hidden font-sans">
      {/* Sidebar */}
      <aside className="w-64 bg-surface border-r border-white/5 flex flex-col">
        <div className="p-6 border-b border-white/5">
          <h1 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-primary to-secondary">
            Career Center
          </h1>
          <p className="text-xs text-textMuted mt-1">Autonomous Coordinator</p>
        </div>

        <nav className="flex-1 p-4 space-y-2">
          <SidebarItem icon={LayoutDashboard} label="Dashboard" active={activeTab === 'vacantes'} onClick={() => setActiveTab('vacantes')} />
          <SidebarItem icon={FileText} label="Directivas (SOP)" active={activeTab === 'sop'} onClick={() => setActiveTab('sop')} />
          <SidebarItem icon={Code} label="Scripts & Skills" active={activeTab === 'scripts'} onClick={() => setActiveTab('scripts')} />
          <SidebarItem icon={Mail} label="Notificaciones" active={activeTab === 'email'} onClick={() => setActiveTab('email')} />
        </nav>

        <div className="p-4 border-t border-white/5">
          <div className="flex items-center space-x-3 px-4 py-2 bg-surfaceHighlight rounded-lg">
            <div className="w-2 h-2 rounded-full bg-green-500 animate-pulse"></div>
            <span className="text-xs text-textMuted">Sistema Activo</span>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 overflow-y-auto p-8 relative">
        <header className="flex flex-col md:flex-row md:items-center justify-between mb-8 gap-4">
          <div>
            <h2 className="text-2xl font-bold">Oportunidades Laborales</h2>
            <p className="text-textMuted text-sm">Explora vacantes en tiempo real.</p>
          </div>

          <div className="flex flex-wrap gap-3">
            {/* Filter: Role */}
            <select
              value={filterRole}
              onChange={(e) => setFilterRole(e.target.value)}
              className="bg-surface border border-white/10 rounded-lg px-3 py-2 text-sm text-text focus:outline-none focus:border-primary"
            >
              <option value="All">Todos los Roles</option>
              <option value="Development">Desarrollo</option>
              <option value="Support">Soporte Técnico</option>
            </select>

            {/* Filter: Region */}
            <select
              value={filterRegion}
              onChange={(e) => setFilterRegion(e.target.value)}
              className="bg-surface border border-white/10 rounded-lg px-3 py-2 text-sm text-text focus:outline-none focus:border-primary"
            >
              <option value="All">Todas las Regiones</option>
              <option value="LATAM">Latinoamérica (LATAM)</option>
              <option value="Global">Global / Anywhere</option>
            </select>

            <button
              onClick={refreshData}
              className={`flex items-center space-x-2 px-4 py-2 bg-primary/10 text-primary rounded-lg hover:bg-primary/20 transition-colors ${loading ? 'opacity-50 cursor-not-allowed' : ''}`}
            >
              <RefreshCw size={16} className={loading ? 'animate-spin' : ''} />
              <span>Actualizar</span>
            </button>
          </div>
        </header>

        {/* Stats Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <StatCard title="Vacantes Mostradas" value={filteredVacantes.length} icon={CheckCircle} color="text-green-500" />
          <StatCard title="Total Disponible" value={vacantes.length} icon={AlertCircle} color="text-blue-500" />
          <StatCard title="Rol Seleccionado" value={filterRole} icon={Code} color="text-purple-500" />
        </div>

        {/* Job List */}
        <div className="space-y-4">
          {filteredVacantes.length > 0 ? (
            filteredVacantes.map((job) => (
              <JobCard key={job.id} job={job} />
            ))
          ) : (
            <div className="text-center py-12 text-textMuted">
              <p>No se encontraron vacantes con estos filtros.</p>
              <button onClick={() => { setFilterRole('All'); setFilterRegion('All'); }} className="text-primary mt-2 hover:underline">Limpiar filtros</button>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}

function SidebarItem({ icon: Icon, label, active, onClick }) {
  return (
    <button
      onClick={onClick}
      className={`w-full flex items-center space-x-3 px-4 py-3 rounded-lg transition-all duration-200 ${active ? 'bg-primary/10 text-primary border-l-2 border-primary' : 'text-textMuted hover:bg-white/5 hover:text-text'}`}
    >
      <Icon size={18} />
      <span className="text-sm font-medium">{label}</span>
    </button>
  );
}

function StatCard({ title, value, icon: Icon, color }) {
  return (
    <div className="glass-panel p-6 flex items-start justify-between hover:border-white/10 transition-colors">
      <div>
        <p className="text-textMuted text-xs uppercase tracking-wider mb-1">{title}</p>
        <h3 className="text-3xl font-bold">{value}</h3>
      </div>
      <div className={`p-3 rounded-lg bg-white/5 ${color}`}>
        <Icon size={24} />
      </div>
    </div>
  );
}

function JobCard({ job }) {
  return (
    <div className="glass-panel p-6 flex flex-col md:flex-row md:items-center justify-between group hover:bg-surfaceHighlight transition-colors">
      <div className="flex items-start space-x-4">
        <div className="w-12 h-12 rounded-lg bg-gradient-to-br from-gray-700 to-gray-800 flex items-center justify-center text-xl font-bold text-white shadow-lg">
          {job.company.charAt(0)}
        </div>
        <div>
          <h3 className="font-semibold text-lg text-white group-hover:text-primary transition-colors">{job.title}</h3>
          <p className="text-sm text-textMuted flex items-center gap-2">
            <span>{job.company}</span>
            <span className="w-1 h-1 rounded-full bg-white/20"></span>
            <span>{job.type}</span>
          </p>
          <div className="flex gap-2 mt-2">
            {job.languages.map(lang => (
              <span key={lang} className="px-2 py-0.5 rounded text-xs bg-white/5 text-textMuted border border-white/5">
                {lang}
              </span>
            ))}
          </div>
        </div>
      </div>

      <div className="mt-4 md:mt-0 flex items-center gap-3">
        <span className="text-xs text-textMuted">{job.date}</span>
        <a
          href={job.url}
          target="_blank"
          rel="noopener noreferrer"
          className="px-4 py-2 bg-primary text-white text-sm font-medium rounded-lg hover:bg-primary/90 transition-colors shadow-lg shadow-primary/20 flex items-center"
        >
          Ver Oferta
        </a>
      </div>
    </div>
  );
}

export default App;
