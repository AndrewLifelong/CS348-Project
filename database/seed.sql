INSERT INTO companies (name) VALUES
('Google'),
('Microsoft'),
('Amazon'),
('Apple');

INSERT INTO statuses (status_name) VALUES
('Applied'),
('Interview'),
('Offer'),
('Rejected');

INSERT INTO applications (company_id, status_id, role, date_applied, notes) VALUES
(1, 2, 'Software Engineer', '2026-10-01', 'Technical interview'),
(2, 1, 'Backend Engineer', '2026-10-05', 'Application submitted'),
(3, 3, 'Software Engineer', '2026-10-10', 'Offer received'),
(4, 1, 'ML Engineer', '2026-10-15', 'Application submitted');