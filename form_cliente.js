// /static/js/form_cliente.js
document.addEventListener('DOMContentLoaded', function() {
    const tipoServicoSelect = document.getElementById('tipo_servico');
    const pacoteOptionsDiv = document.getElementById('pacote_options');
    const numSessoesInput = document.getElementById('numero_sessoes');
    const sessoesGridDiv = document.getElementById('sessoes_grid');

    function togglePacoteOptions() {
        if (tipoServicoSelect.value === 'Pacote') {
            pacoteOptionsDiv.style.display = 'block';
        } else {
            pacoteOptionsDiv.style.display = 'none';
            sessoesGridDiv.innerHTML = ''; // Limpa a grade se não for pacote
        }
    }

    function generateSessoesGrid() {
        const count = parseInt(numSessoesInput.value, 10);
        sessoesGridDiv.innerHTML = ''; // Limpa a grade antiga
        if (count > 0 && count < 50) { // Limite de 50 para segurança
            const table = document.createElement('table');
            table.className = 'tabela-sessoes';
            table.innerHTML = `<thead><tr><th>Sessão</th><th>Data e Hora</th></tr></thead>`;
            const tbody = document.createElement('tbody');
            for (let i = 1; i <= count; i++) {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td>${i}</td>
                    <td><input type="datetime-local" name="data_hora_sessao[]" class="form-control"></td>
                `;
                tbody.appendChild(row);
            }
            table.appendChild(tbody);
            sessoesGridDiv.appendChild(table);
        }
    }

    tipoServicoSelect.addEventListener('change', togglePacoteOptions);
    numSessoesInput.addEventListener('input', generateSessoesGrid);

    // Inicializa o estado do formulário ao carregar a página
    togglePacoteOptions();
});