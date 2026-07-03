export default function AuthCard({ title, subtitle, children }) {
  return (
    <section className="container py-5">
      <div className="row justify-content-center">
        <div className="col-md-8 col-lg-5">
          <div className="card border-0 shadow-sm">
            <div className="card-body p-4">
              <h1 className="h3 fw-bold mb-2">{title}</h1>
              <p className="text-secondary mb-4">{subtitle}</p>
              {children}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

