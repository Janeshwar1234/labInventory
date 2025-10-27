/* script.js
     Provides client-side functions for view_lab.html
*/

// Fetch lab inventory from API and populate the page
function fetchLabDataAndPopulatePage(labId) {
    console.log('Fetching lab data for labId:', labId);
    return fetch('/api/inventory/')
        .then((res) => res.json())
        .then((data) => {
            console.log('Received data:', data);
            // Filter by labId if available; otherwise pick the first record
            let lab = null;
            if (Array.isArray(data) && data.length) {
                if (labId) {
                    // Match by LAB_NAME (primary identifier)
                    lab = data.find((row) => {
                        return row.LAB_NAME && row.LAB_NAME.toString() === labId.toString();
                    }) || null;
                    
                    if (!lab) {
                        console.warn(`Lab "${labId}" not found. Available labs:`, data.map(d => d.LAB_NAME));
                    }
                }
                if (!lab) {
                    lab = data[0];
                }
            }
            if (!lab) {
                // Show error message if specific lab was requested but not found
                if (labId) {
                    document.getElementById('lab_name_display').textContent = `Lab "${labId}" not found`;
                    document.getElementById('num_computers_display').textContent = '—';
                    document.getElementById('num_monitors_display').textContent = '—';
                    document.getElementById('num_mouse_display').textContent = '—';
                    document.getElementById('num_keyboards_display').textContent = '—';
                    document.getElementById('num_chairs_display').textContent = '—';
                    document.getElementById('num_cables_display').textContent = '—';
                    document.getElementById('num_cpu_display').textContent = '—';
                    document.getElementById('issues_in_lab_display').textContent = 'Lab not found in database';
                    document.getElementById('future_requirements_display').textContent = 'Please check the lab name and try again';
                    document.getElementById('immediate_requirements_display').textContent = 'Or create a new lab';
                    
                    // Show error in detailed section
                    const container = document.getElementById('detailed-section');
                    if (container) {
                        container.innerHTML = `
                            <h2 class="text-2xl font-bold mb-6 flex items-center" style="color: var(--color-neon-cyan)">
                                <i class="fas fa-exclamation-triangle mr-3" style="color: var(--color-vibrant-magenta)"></i>
                                Lab Not Found
                            </h2>
                            <div class="col-span-full text-center text-red-400 py-8 rounded-lg border-2 border-red-500" style="background-color: #1A1A40;">
                                <i class="fas fa-exclamation-circle mr-3 text-red-500"></i> 
                                Lab "${labId}" was not found in the database.
                            </div>
                        `;
                    }
                }
                return;
            }

            // Map model fields to template IDs (make sensible defaults)
            document.getElementById('lab_name_display').textContent = lab.LAB_NAME || '—';
            document.getElementById('num_computers_display').textContent = (lab.COMPUTERS ?? lab.no_of_computers) ?? '—';
            document.getElementById('num_monitors_display').textContent = (lab.MONITORS ?? lab.no_of_monitors) ?? '—';
            document.getElementById('num_mouse_display').textContent = (lab.mouse ?? lab.no_of_mouse) ?? '—';
            document.getElementById('num_keyboards_display').textContent = (lab.keyboard ?? lab.no_of_keyboard) ?? '—';
            document.getElementById('num_chairs_display').textContent = (lab.computer_chairs ?? lab.no_of_computer_chairs) ?? '—';
            document.getElementById('num_cables_display').textContent = (lab.ethernet_cables ?? lab.no_of_ethernet_cables) ?? '—';
            document.getElementById('num_cpu_display').textContent = (lab.CPU_units ?? lab.no_of_CPU_units) ?? '—';
            document.getElementById('issues_in_lab_display').textContent = (
                lab.Lab_Requirements_and_Notes_Current_Issues_in_Lab || lab.General_Lab_Issues || lab.Current_Issues_in_lab || 'No general lab issues reported.'
            );
            document.getElementById('future_requirements_display').textContent = (
                lab.Future_Requirements || lab.Future_Planning || 'No future plans documented.'
            );
            document.getElementById('immediate_requirements_display').textContent = (
                lab.Immediate_Requirements || lab.URGENT_Immediate_Needs || 'No immediate urgent needs.'
            );

            // Get detailed inventory from the lab data
            let detailed = [];
            if (lab.detailed_inventory && Array.isArray(lab.detailed_inventory)) {
                detailed = lab.detailed_inventory;
            } else if (lab.detailed_inventory) {
                try { 
                    detailed = JSON.parse(lab.detailed_inventory); 
                } catch (e) { 
                    console.error('Failed to parse detailed_inventory:', e);
                    detailed = [];
                }
            }

            // Call the page's generator
            if (typeof generateComputerCards === 'function') {
                generateComputerCards(detailed);
            }
            // Also render the full detailed HTML feed into the detailed-section
            if (typeof renderFeed === 'function') {
                renderFeed(lab, detailed);
            }
        })
        .catch((err) => {
            console.error('Failed to fetch lab inventory:', err);
        });
}

// initializePage is called from the template once the script and DOM are ready
function initializePage() {
    console.log('initializePage called');
    const params = new URLSearchParams(window.location.search);
    const labId = params.get('labId') || null;
    document.getElementById('lab-id-display').textContent = labId || 'CS-205';
    fetchLabDataAndPopulatePage(labId);
}

// Make initializePage available globally
window.initializePage = initializePage;

// Expose a RenderView alias for backward compatibility
function RenderView() { return fetchLabDataAndPopulatePage(); }
window.RenderView = RenderView;

// renderFeed builds the larger HTML block for the Detailed Computer Inventory section
function renderFeed(lab, detailedInventory) {
        const container = document.getElementById('detailed-section');
        if (!container) return;

        // Header/title block
        let html = `
        <h2 class="text-2xl font-bold mb-6 flex items-center" style="color: var(--color-neon-cyan)">
            <i class="fas fa-list-ol mr-3" style="color: var(--color-vibrant-magenta)"></i>
            Detailed Computer Inventory
        </h2>

        <div id="computers-list" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
        `;

        if (!Array.isArray(detailedInventory) || detailedInventory.length === 0) {
                html += `
                <div class="col-span-full text-center text-xl text-red-400 py-8 rounded-lg border-2 border-red-500" style="background-color: #1A1A40;">
                        <i class="fas fa-exclamation-circle mr-3 text-red-500"></i> NO COMPUTER INVENTORY FOUND.
                </div>`;
        } else {
                detailedInventory.forEach(item => {
                        const index = item.unit || item.unit_number || '—';
                        const isWorking = (typeof item.isWorking === 'boolean') ? item.isWorking : (item.status !== 'Not Working');
                        const assigned = item.assignedTo || item.assigned_to || 'Unassigned';
                        const issue = item.issue || item.issue_description || '';

                        const cardClasses = isWorking ? 'status-working' : 'status-issue';
                        const statusIcon = isWorking ? 'fas fa-check-circle' : 'fas fa-times-circle';
                        const statusText = isWorking ? 'WORKING' : 'NOT WORKING';

                        const issueBlock = isWorking ? '' : `<div class="mt-3 pt-3 border-t border-white border-opacity-30"><p class="text-sm font-bold flex items-center mb-1"><i class="fas fa-wrench mr-2 text-white"></i> SPECIFIC ISSUE:</p><p class="text-xs font-medium italic text-red-200">${issue || 'Issue not specified.'}</p></div>`;

                        html += `
                        <div class="p-4 rounded-xl shadow-lg border-2 border-black transition duration-300 transform hover:scale-[1.03] ${cardClasses}">
                            <div class="text-center p-2 rounded-t-lg mb-3 font-extrabold text-lg border-b-2 border-white border-opacity-20">
                                <i class="${statusIcon} mr-2"></i> UNIT ${index} - ${statusText}
                            </div>
                            <p class="text-sm font-semibold flex items-center mt-2"><i class="fas fa-user-tag mr-2" style="color: var(--color-vibrant-magenta);"></i> ASSIGNED TO: <span class="ml-2 font-bold">${assigned}</span></p>
                            ${issueBlock}
                        </div>
                        `;
                });
        }

        html += `</div>`;
        container.innerHTML = html;
}

window.renderFeed = renderFeed;
