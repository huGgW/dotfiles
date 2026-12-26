return {
    {
        "A7Lavinraj/fyler.nvim",
        branch = "stable",
        dependencies = {
            "nvim-mini/mini.nvim"
        },
        keys = {
            {
                "<leader>te",
                function()
                    require("fyler").open({
                        kind = "split_left_most"
                    })
                end,
                desc = "Fyler(Explorer)"
            },
        },
        config = function()
            require("fyler").setup({
                default_explorer = true,
                integrations = {
                    icon = 'nvim_web_devicons'
                }
            })
        end,
    },
    {
        "HiPhish/rainbow-delimiters.nvim",
        submodules = false,
        event = "BufReadPre",
    },
    {
        "lewis6991/gitsigns.nvim",
        event = "BufRead",
        config = function()
            require("gitsigns").setup()
        end,
    },
    {
        "esmuellert/codediff.nvim",
        dependencies = { "MunifTanjim/nui.nvim" },
        cmd = { "CodeDiff" },
        config = function()
            require("codediff").setup({
                -- Diff view behavior
                diff = {
                    compute_moves = true, -- Detect moved code blocks (opt-in, matches VSCode experimental.showMoves)
                    keymaps = {
                        view = {
                            toggle_layout = "gl", -- Toggle between side-by-side and inline layout
                        }
                    },
                },
            })
        end,
    },
    {
        "christoomey/vim-tmux-navigator",
    },
    {
        "kylechui/nvim-surround",
        version = "^3.0.0", -- Use for stability; omit to use `main` branch for the latest features
        event = "VeryLazy",
        config = function()
            require("nvim-surround").setup({})
        end,
    },
    {
        "mg979/vim-visual-multi",
        branch = master,
        lazy = false,
    },
    {
        "folke/which-key.nvim",
        event = "VeryLazy",
        opts = {},
        keys = {
            {
                "<leader>?",
                function()
                    require("which-key").show({ global = false })
                end,
                desc = "Buffer Local Keymaps (which-key)",
            },
        },
    },
    {
        "folke/trouble.nvim",
        opts = {},
        cmd = "Trouble",
        keys = {
            {
                "<leader>xx",
                "<cmd>Trouble diagnostics toggle<cr>",
                desc = "Diagnostics (Trouble)",
            },
            {
                "<leader>xX",
                "<cmd>Trouble diagnostics toggle filter.buf=0<cr>",
                desc = "Buffer Diagnostics (Trouble)",
            },
        },
    },
    {
        "iamcco/markdown-preview.nvim",
        cmd = { "MarkdownPreviewToggle", "MarkdownPreview", "MarkdownPreviewStop" },
        ft = { "markdown" },
        build = ":call mkdp#util#install()"
    },
    {
        'MeanderingProgrammer/render-markdown.nvim',
        ft = { "markdown" },
        dependencies = {
            -- 'nvim-treesitter/nvim-treesitter',
            'nvim-mini/mini.nvim',
        },
        opts = {
            file_types = { "markdown" },
        },
        config = function()
            require("render-markdown").setup({
                completions = {
                    lsp = { enabled = true },
                },
                code = {
                    enabled = true,
                    disable = {
                        "mermaid",
                        "math",
                    },
                },
            })
        end,
    },
    {
        "nmac427/guess-indent.nvim",
        lazy = false,
        config = function()
            require("guess-indent").setup({})
        end,
    },
    {
        "jinh0/eyeliner.nvim",
        opts = {
            highlight_on_key = true,
        }
    },
    {
        "folke/todo-comments.nvim",
        config = function()
            require("todo-comments").setup()
            vim.api.nvim_create_user_command("TODO", function()
                Snacks.picker.todo_comments()
            end, { desc = "Todo Comments" })
        end,
    },
    {
        "zion-off/mole.nvim",
        dependencies = { "MunifTanjim/nui.nvim" },
        opts = {
            capture_mode = "location",
            virtual_text = true,
        },
    },
    {
        "MarcusSanchez/crease.nvim",
        opts = {},
    },
}
